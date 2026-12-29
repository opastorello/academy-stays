#!/usr/bin/env python3
"""Generate README.md from the kb/ mirror (article frontmatter).

Run after update_docs.py in CI. Regenerates the full index: structure by
category and article tables with title, date and source link.
"""

import os
import re
import subprocess
from datetime import datetime, timezone, timedelta

BRT = timezone(timedelta(hours=-3))
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KB_DIR = os.path.join(BASE_DIR, 'kb')
PORTAL_URL = 'https://academy.stays.net/en/support/home/'


def parse_frontmatter(text):
    """Parse a simple scalar YAML frontmatter block into a dict."""
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    data = {}
    if not m:
        return data
    for line in m.group(1).splitlines():
        if ':' in line:
            key, _, value = line.partition(':')
            data[key.strip()] = value.strip().strip('"')
    return data


def collect_articles():
    """[{top, dir, name, title, updated, source}] sorted by path/title."""
    articles = []
    for root, _dirs, files in os.walk(KB_DIR):
        for name in sorted(files):
            if not name.endswith('.md'):
                continue
            filepath = os.path.join(root, name)
            rel = os.path.relpath(filepath, KB_DIR)
            parts = rel.split(os.sep)
            with open(filepath, encoding='utf-8') as f:
                meta = parse_frontmatter(f.read())
            articles.append({
                'top': parts[0],
                'dir': '/'.join(parts[:-1]),
                'name': name,
                'title': meta.get('title') or name[:-3],
                'updated': meta.get('updated', ''),
                'source': meta.get('source', ''),
            })
    articles.sort(key=lambda a: (a['dir'].lower(), a['title'].lower()))
    return articles


def content_changed():
    """True if the sync touched anything besides README.md."""
    result = subprocess.run(
        ['git', 'status', '--porcelain', '--', '.', ':(exclude)README.md'],
        cwd=BASE_DIR, capture_output=True, text=True)
    return result.returncode != 0 or bool(result.stdout.strip())


def updated_date(readme_path):
    """Date of the last content change: today only if this sync changed something."""
    if os.path.exists(readme_path) and not content_changed():
        with open(readme_path, encoding='utf-8') as f:
            m = re.search(r'<!-- badge:date -->!\[(\d{4}-\d{2}-\d{2})\]', f.read())
        if m:
            return m.group(1)
    return datetime.now(BRT).strftime('%Y-%m-%d')


def build_readme(articles, updated):
    total = len(articles)
    dirs = []
    for a in articles:
        if a['dir'] not in dirs:
            dirs.append(a['dir'])

    lines = [
        '# Stays Academy Docs',
        '',
        f'> Markdown mirror of the [Stays Academy]({PORTAL_URL}) — '
        'auto-updated daily via GitHub Actions.',
        '',
        f'[![CI](https://github.com/opastorello/academy-stays/actions/workflows/update-docs.yml/badge.svg)'
        f'](https://github.com/opastorello/academy-stays/actions/workflows/update-docs.yml) '
        f'<!-- badge:files -->![{total} files](https://img.shields.io/badge/files-{total}-blue)<!-- /badge --> '
        f'<!-- badge:date -->![{updated}](https://img.shields.io/badge/updated-{updated.replace("-", "--")}-green)<!-- /badge -->',
        '',
        f'**Source:** {PORTAL_URL} · **Language:** English (en-US originals) · '
        '**Format:** one `.md` file per article, with YAML frontmatter (title, '
        'document id, category, updated date and source URL).',
        '',
        '---',
        '',
        '## Structure',
        '',
        '| Directory | Files |',
        '|---|---|',
    ]
    for d in dirs:
        count = sum(1 for a in articles if a['dir'] == d)
        lines.append(f'| `kb/{d}/` | {count} |')
    lines += [
        '| `catalog.json` | — | Full index (categories + articles), generated on every sync |',
        '| `skill.md` | — | Usage guide for agents/LLMs |',
        '',
        '---',
        '',
        '> To find an article, use `catalog.json` or `grep -ri` over `kb/`. '
        'Each file has a `source:` frontmatter field with the official URL.',
        '',
    ]

    for d in dirs:
        lines += [f'## {d.replace("-", " ").title()}', '']
        lines += ['| File | Title | Updated | Source |', '|---|---|---|---|']
        for a in articles:
            if a['dir'] == d:
                source = f"[link]({a['source']})" if a['source'] else ''
                lines.append(f"| `{a['name']}` | {a['title']} | {a['updated']} | {source} |")
        lines.append('')
    return '\n'.join(lines).rstrip() + '\n'


def main():
    articles = collect_articles()
    readme_path = os.path.join(BASE_DIR, 'README.md')
    text = build_readme(articles, updated_date(readme_path))
    if os.path.exists(readme_path):
        with open(readme_path, encoding='utf-8') as f:
            if f.read() == text:
                print(f'README unchanged — {len(articles)} files')
                return
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'README updated — {len(articles)} files')


if __name__ == '__main__':
    main()
