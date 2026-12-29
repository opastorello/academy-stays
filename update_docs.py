#!/usr/bin/env python3
"""
Stays Academy Updater
=====================
Mirrors the public Stays Academy Knowledge Base (academy.stays.net) into
local markdown, syncing against its Firestore backend on every run.

USAGE:
  python update_docs.py              # update everything
  python update_docs.py --dry-run    # show changes without saving
  python update_docs.py --workers 10

SOURCE:
  Firestore REST API (public web apiKey, no authentication) of the
  "knowledge-hub-8987c" project, portal "academy", language "en-US".
  Flow: list categories -> runQuery published/external documents -> write
  kb/<parent>/<category>/<doc-slug>.md + catalog.json
  Document bodies already arrive as pre-rendered Markdown in the
  "content" field; "contentHtml" is used as fallback only.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone, timedelta
from html.parser import HTMLParser

BRT = timezone(timedelta(hours=-3))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ID = 'knowledge-hub-8987c'
API_KEY = 'AIzaSyC4haS13lqV6o2RfaH5v9EXrr9TjED9OJg'
PORTAL = 'academy'
LANG = 'en-US'
PORTAL_URL = 'https://academy.stays.net/en/support/home/'
PAGE_LIMIT = 300        # categories list page size
QUERY_LIMIT = 2000      # documents runQuery limit (en-US published: ~963)
DEFAULT_WORKERS = 10
MIN_FETCH_RATIO = 0.9   # abort if the portal returns fewer articles than this share of kb/
REQUEST_TIMEOUT = 30
MAX_RETRIES = 3

FIRESTORE_BASE = f'https://firestore.googleapis.com/v1/projects/{PROJECT_ID}/databases/(default)/documents'

_print_lock = threading.Lock()


def safe_print(*args, **kwargs):
    with _print_lock:
        print(*args, **kwargs)


# ── HTTP ──────────────────────────────────────────────────────────────────────

def http_get(url, retries=MAX_RETRIES):
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'application/json',
            })
            with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
                return resp.read()
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
            last_err = e
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
    raise last_err


def http_post_json(url, payload, retries=MAX_RETRIES):
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Accept': 'application/json',
                'Content-Type': 'application/json',
            })
            with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
                return json.loads(resp.read().decode('utf-8'))
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
            last_err = e
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
    raise last_err


# ── Firestore value decoding ──────────────────────────────────────────────────

def decode_value(value):
    """Unwrap a Firestore REST typed value into a plain Python value."""
    if not isinstance(value, dict) or len(value) != 1:
        return value
    kind, raw = next(iter(value.items()))
    if kind in ('stringValue', 'timestampValue'):
        return raw
    if kind == 'integerValue':
        try:
            return int(raw)
        except (TypeError, ValueError):
            return raw
    if kind == 'doubleValue':
        return float(raw)
    if kind == 'booleanValue':
        return bool(raw)
    if kind == 'nullValue':
        return None
    if kind == 'arrayValue':
        return [decode_value(v) for v in raw.get('values', [])]
    if kind == 'mapValue':
        return {k: decode_value(v) for k, v in raw.get('fields', {}).items()}
    if kind == 'geoPointValue':
        return {'latitude': raw.get('latitude'), 'longitude': raw.get('longitude')}
    return raw


def decode_document(document):
    fields = {k: decode_value(v) for k, v in document.get('fields', {}).items()}
    fields['_id'] = document['name'].rsplit('/', 1)[-1]
    return fields


# ── Firestore API ─────────────────────────────────────────────────────────────

def fetch_categories():
    """List all category documents (paginated)."""
    categories = []
    url = f'{FIRESTORE_BASE}/categories?pageSize={PAGE_LIMIT}&key={API_KEY}'
    while url:
        data = json.loads(http_get(url).decode('utf-8'))
        categories.extend(decode_document(d) for d in data.get('documents', []))
        token = data.get('nextPageToken')
        url = (f'{FIRESTORE_BASE}/categories?pageSize={PAGE_LIMIT}'
               f'&pageToken={token}&key={API_KEY}') if token else None
    return categories


def fetch_documents():
    """Published, externally visible en-US documents of the academy portal."""
    def eq(path, value):
        return {'fieldFilter': {'field': {'fieldPath': path}, 'op': 'EQUAL',
                                'value': {'stringValue': value}}}

    payload = {'structuredQuery': {
        'from': [{'collectionId': 'documents'}],
        'where': {'compositeFilter': {'op': 'AND', 'filters': [
            eq('portal', PORTAL), eq('status', 'published'),
            eq('visibility', 'external'), eq('lang', LANG),
        ]}},
        'limit': QUERY_LIMIT,
    }}
    results = http_post_json(f'{FIRESTORE_BASE}:runQuery?key={API_KEY}', payload)
    documents = []
    for entry in results:
        if isinstance(entry, dict) and 'document' in entry:
            documents.append(decode_document(entry['document']))
        elif isinstance(entry, dict) and 'error' in entry:
            raise RuntimeError(f"Firestore runQuery error: {entry['error']}")
    return documents


# ── HTML → Markdown (fallback only) ───────────────────────────────────────────

class HTMLToMarkdown(HTMLParser):
    SKIP_TAGS = {'script', 'style', 'noscript'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.result = []
        self._list_stack = []
        self._list_counter = []
        self._in_pre = False
        self._in_table = False
        self._table_rows = []
        self._current_row = []
        self._current_cell = None
        self._skip_depth = 0
        self._link_href = None

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP_TAGS:
            self._skip_depth += 1
            return
        if self._skip_depth:
            return
        attrs = dict(attrs)
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.result.append('\n' + '#' * int(tag[1]) + ' ')
        elif tag == 'p':
            self.result.append('\n\n')
        elif tag == 'br':
            self.result.append('  \n')
        elif tag in ('strong', 'b'):
            self.result.append('**')
        elif tag in ('em', 'i'):
            self.result.append('*')
        elif tag == 'code' and not self._in_pre:
            self.result.append('`')
        elif tag == 'pre':
            self._in_pre = True
            self.result.append('\n```\n')
        elif tag == 'ul':
            self._list_stack.append('ul'); self._list_counter.append(0)
        elif tag == 'ol':
            self._list_stack.append('ol'); self._list_counter.append(0)
        elif tag == 'li':
            if self._list_stack:
                indent = '  ' * (len(self._list_stack) - 1)
                if self._list_stack[-1] == 'ul':
                    self.result.append(f'\n{indent}- ')
                else:
                    self._list_counter[-1] += 1
                    self.result.append(f'\n{indent}{self._list_counter[-1]}. ')
        elif tag == 'a':
            self._link_href = attrs.get('href', '')
            self.result.append('[')
        elif tag == 'table':
            self._in_table = True; self._table_rows = []
        elif tag == 'tr':
            self._current_row = []
        elif tag in ('td', 'th'):
            self._current_cell = []
        elif tag == 'blockquote':
            self.result.append('\n> ')
        elif tag == 'hr':
            self.result.append('\n---\n')
        elif tag == 'img' and attrs.get('src'):
            self.result.append(f"![{attrs.get('alt', 'image')}]({attrs['src']})")

    def handle_endtag(self, tag):
        if tag in self.SKIP_TAGS and self._skip_depth:
            self._skip_depth -= 1
            return
        if self._skip_depth:
            return
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.result.append('\n')
        elif tag in ('strong', 'b'):
            self.result.append('**')
        elif tag in ('em', 'i'):
            self.result.append('*')
        elif tag == 'code' and not self._in_pre:
            self.result.append('`')
        elif tag == 'pre':
            self._in_pre = False
            self.result.append('\n```\n')
        elif tag in ('ul', 'ol'):
            if self._list_stack:
                self._list_stack.pop(); self._list_counter.pop()
            self.result.append('\n')
        elif tag == 'a':
            self.result.append(f']({self._link_href or ""})')
            self._link_href = None
        elif tag in ('td', 'th'):
            if self._current_cell is not None:
                self._current_row.append(''.join(self._current_cell).strip())
                self._current_cell = None
        elif tag == 'tr':
            if self._current_row:
                self._table_rows.append(self._current_row)
        elif tag == 'table':
            self._in_table = False
            if self._table_rows:
                self.result.append('\n')
                for i, row in enumerate(self._table_rows):
                    self.result.append('| ' + ' | '.join(c.replace('|', '\\|') for c in row) + ' |\n')
                    if i == 0:
                        self.result.append('|' + '---|' * len(row) + '\n')
                self.result.append('\n')
        elif tag == 'p':
            self.result.append('\n')

    def handle_data(self, data):
        if self._skip_depth:
            return
        if self._current_cell is not None:
            self._current_cell.append(data)
        else:
            self.result.append(data)

    def get_markdown(self):
        text = ''.join(self.result)
        text = re.sub(r'[ \t]+\n', '\n', text)
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip()


def html_to_markdown(html):
    parser = HTMLToMarkdown()
    parser.feed(html or '')
    return parser.get_markdown()


# ── Markdown builders ─────────────────────────────────────────────────────────

def slugify(value):
    """ASCII-safe slug from any display name."""
    normalized = unicodedata.normalize('NFKD', str(value or ''))
    ascii_text = normalized.encode('ascii', 'ignore').decode('ascii')
    slug = re.sub(r'[^a-z0-9]+', '-', ascii_text.lower()).strip('-')
    return slug or 'article'


def _yaml_escape(value):
    return '"' + str(value).replace('\\', '\\\\').replace('"', '\\"') + '"'


def _date(value):
    return str(value)[:10] if value else ''


def category_display_name(category):
    """Prefer the en-US localization name, fall back to original name/slug."""
    if not category:
        return ''
    localizations = category.get('localizations') or {}
    en = localizations.get(LANG) or {}
    return en.get('name') or category.get('name') or category.get('slug') or category.get('_id', '')


def category_folder(category, by_id):
    """Folder path for a document's category: [parent/,] category/."""
    if not category:
        return []
    parts = []
    parent = by_id.get(category.get('parentId')) if category.get('parentId') else None
    if parent:
        parts.append(slugify(category_display_name(parent)))
    parts.append(slugify(category_display_name(category)))
    return parts


def document_to_markdown(doc, folder):
    title = doc.get('title') or doc.get('slug') or doc.get('_id', 'Untitled')
    body = (doc.get('content') or '').strip()
    if not body and doc.get('contentHtml'):
        body = html_to_markdown(doc['contentHtml'])
    hierarchy = doc.get('hierarchy') or {}
    source = doc.get('source') or {}
    frontmatter = [
        '---',
        f'title: {_yaml_escape(title)}',
        f'document_id: {_yaml_escape(doc.get("_id", ""))}',
        f'slug: {_yaml_escape(doc.get("slug", ""))}',
        f'lang: {_yaml_escape(doc.get("lang", LANG))}',
        f'portal: {_yaml_escape(doc.get("portal", PORTAL))}',
        f'category: {_yaml_escape("/".join(folder))}',
        f'category_id: {_yaml_escape(hierarchy.get("categoryId", ""))}',
        f'category_name: {_yaml_escape(hierarchy.get("categoryName", ""))}',
        f'subcategory: {_yaml_escape(hierarchy.get("subcategoryName", ""))}',
        f'subcategory_id: {_yaml_escape(hierarchy.get("subcategoryId", ""))}',
        f'source: {_yaml_escape(source.get("url", ""))}',
        f'updated: {_yaml_escape(_date(doc.get("updatedAt")))}',
        f'created: {_yaml_escape(_date(doc.get("createdAt")))}',
        f'content_hash: {_yaml_escape(doc.get("contentHash", ""))}',
    ]
    if doc.get('tags'):
        frontmatter.append(f'tags: {_yaml_escape(", ".join(str(t) for t in doc["tags"]))}')
    frontmatter.append('---')
    return '\n'.join(frontmatter) + f'\n\n# {title}\n\n{body}\n'


# ── File helpers ──────────────────────────────────────────────────────────────

def file_hash(content):
    return hashlib.md5(content.encode('utf-8')).hexdigest()


def write_if_changed(filepath, content, dry_run):
    """Return 'new' | 'updated' | 'unchanged'."""
    if os.path.exists(filepath):
        with open(filepath, encoding='utf-8') as f:
            if file_hash(f.read()) == file_hash(content):
                return 'unchanged'
        status = 'updated'
    else:
        status = 'new'
    if not dry_run:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    return status


# ── Main update logic ─────────────────────────────────────────────────────────

def _process_document(doc, by_id, dry_run):
    try:
        hierarchy = doc.get('hierarchy') or {}
        category = by_id.get(hierarchy.get('categoryId'))
        folder = category_folder(category, by_id)
        markdown = document_to_markdown(doc, folder)
        filepath = os.path.join(BASE_DIR, 'kb', *folder, f'{slugify(doc.get("slug"))}.md')
        status = write_if_changed(filepath, markdown, dry_run)
        if status != 'unchanged':
            safe_print(f"  [{status.upper()}] {'/'.join(folder)}/{os.path.basename(filepath)}")
        return status, {
            'title': doc.get('title'),
            'document_id': doc.get('_id'),
            'slug': doc.get('slug'),
            'lang': doc.get('lang', LANG),
            'portal': doc.get('portal', PORTAL),
            'category': '/'.join(folder),
            'category_id': hierarchy.get('categoryId'),
            'category_name': hierarchy.get('categoryName'),
            'subcategory': hierarchy.get('subcategoryName'),
            'source': (doc.get('source') or {}).get('url'),
            'updated': _date(doc.get('updatedAt')),
            'file': os.path.relpath(filepath, BASE_DIR),
        }
    except Exception as e:
        safe_print(f"  [ERROR] {doc.get('_id')}: {e}")
        return 'error', None


def update_documents(documents, by_id, dry_run, workers):
    totals = {'new': 0, 'updated': 0, 'unchanged': 0, 'errors': 0}
    catalog_articles = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = {ex.submit(_process_document, d, by_id, dry_run): d for d in documents}
        for fut in as_completed(futures):
            status, entry = fut.result()
            totals['new' if status == 'new' else 'updated' if status == 'updated'
                   else 'errors' if status == 'error' else 'unchanged'] += 1
            if entry:
                catalog_articles.append(entry)
    return totals, catalog_articles


def local_files():
    """Paths of the mirrored articles, relative to the repo root."""
    return {os.path.relpath(os.path.join(root, name), BASE_DIR)
            for root, _dirs, files in os.walk(os.path.join(BASE_DIR, 'kb'))
            for name in files if name.endswith('.md')}


def remove_unpublished(articles, dry_run):
    """Delete articles that left the portal (or moved to another folder)."""
    stale = sorted(local_files() - {a['file'] for a in articles})
    for path in stale:
        safe_print(f"  [REMOVED] {path}")
        if not dry_run:
            os.remove(os.path.join(BASE_DIR, path))
    return len(stale)


def write_catalog(categories, articles, dry_run):
    catalog = {
        'generatedAt': datetime.now(BRT).isoformat(timespec='seconds'),
        'portal': PORTAL_URL,
        'firestoreProject': PROJECT_ID,
        'portalId': PORTAL,
        'locale': LANG,
        'categories': categories,
        'articles': sorted(articles, key=lambda a: (a['category'], a['title'].lower(), a['document_id'])),
    }
    path = os.path.join(BASE_DIR, 'catalog.json')
    if os.path.exists(path) and not dry_run:
        try:
            with open(path, encoding='utf-8') as f:
                old = json.load(f)
            if (old.get('categories') == catalog['categories']
                    and old.get('articles') == catalog['articles']):
                safe_print(f"[catalog.json] unchanged — {len(articles)} articles, "
                           f"{len(categories)} categories")
                return
        except (json.JSONDecodeError, OSError):
            pass
    status = write_if_changed(path, json.dumps(catalog, indent=2, ensure_ascii=False) + '\n',
                              dry_run)
    safe_print(f"[catalog.json] {status} — {len(articles)} articles, {len(categories)} categories")


def main():
    parser = argparse.ArgumentParser(description='Update the Stays Academy documentation')
    parser.add_argument('--dry-run', action='store_true', help='Show changes without saving')
    parser.add_argument('--workers', type=int, default=DEFAULT_WORKERS)
    args = parser.parse_args()

    print(f"{'[DRY RUN] ' if args.dry_run else ''}Starting update -- "
          f"{datetime.now(BRT).strftime('%Y-%m-%d %H:%M:%S')}")

    print('Fetching categories...')
    categories = fetch_categories()
    by_id = {c['_id']: c for c in categories}
    print(f"Categories: {len(categories)}")

    print('Fetching documents...')
    documents = fetch_documents()
    print(f"Documents ({LANG}, published, external): {len(documents)}\n")
    mirrored = len(local_files())
    if not categories or len(documents) < mirrored * MIN_FETCH_RATIO:
        sys.exit(f"Portal returned {len(categories)} categories and {len(documents)} articles, "
                 f"but {mirrored} are mirrored: "
                 "incomplete response, nothing was changed")

    totals, articles = update_documents(documents, by_id, args.dry_run, args.workers)
    # a failed article has no entry, so its file would look unpublished
    removed = 0 if totals['errors'] else remove_unpublished(articles, args.dry_run)

    # Catalog: academy categories only, with folder + computed article counts.
    counts = {}
    for a in articles:
        counts[a['category']] = counts.get(a['category'], 0) + 1
    catalog_categories = []
    for c in categories:
        if c.get('portal') != PORTAL:
            continue
        folder = '/'.join(category_folder(c, by_id))
        en = (c.get('localizations') or {}).get(LANG) or {}
        catalog_categories.append({
            'id': c.get('_id'),
            'name': en.get('name') or c.get('name'),
            'name_original': c.get('name'),
            'slug': c.get('slug'),
            'description': en.get('description') or c.get('description') or '',
            'parent_id': c.get('parentId'),
            'folder': folder,
            'articles_count': counts.get(folder, 0),
        })
    catalog_categories.sort(key=lambda c: (c['folder'] or ''))
    write_catalog(catalog_categories, articles, args.dry_run)

    print(f"\n{'-' * 40}")
    print(f"  New:        {totals['new']}")
    print(f"  Updated:    {totals['updated']}")
    print(f"  Unchanged:  {totals['unchanged']}")
    print(f"  Removed:    {removed}")
    print(f"  Errors:     {totals['errors']}")
    if args.dry_run:
        print("  (dry-run: no file was modified)")


if __name__ == '__main__':
    main()
