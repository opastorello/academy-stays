# Skill: Stays Academy

## Overview

Local markdown mirror of the Stays Academy Knowledge Base
([academy.stays.net/en/support/home/](https://academy.stays.net/en/support/home/)).
Stays.net is a property-management / channel-manager platform for
short-term rentals (Airbnb, Booking.com, Vrbo, etc.). The Academy holds
how-to guides, integration setup and troubleshooting for hosts and
property managers.

Articles are in English (en-US originals from the portal) and synced
daily via GitHub Actions (`update_docs.py`).

> **Live reference:** `README.md` is regenerated on every sync with the
> complete article list (file, title, date and source link) — CI keeps it
> up to date. `catalog.json` holds the same index as JSON.

---

## Navigation

```
academy-stays/
├── kb/                → articles in markdown, grouped by category
├── catalog.json       → full index: categories + articles (id, slug, URL)
├── README.md          → human-readable index by category
└── update_docs.py     → sync tool (Firestore REST → markdown)
```

Each file in `kb/` has YAML frontmatter:

```yaml
---
title: "How does the Besty AI integration with Stays work?"
document_id: "stays_doc_1780681107416_en_us"
slug: "como-funciona-a-integracao-da-besty-ai-com-stays"
lang: "en-US"
portal: "academy"
category: "app-center-partnerships"
category_id: "36000193061"
category_name: "App Center - Parcerias"
subcategory: ""
subcategory_id: ""
source: ""                      # official URL when available
updated: "2026-06-05"
created: "2026-06-05"
content_hash: "2249d05d461b1cb2"
---
```

**Finding an article:**
1. Start from `README.md` (category section) or `catalog.json`.
2. Search by text: `grep -ri "minimum stay" kb/`
3. Search by category folder: `kb/<category>/` (e.g. `kb/listings/`,
   `kb/payment-channels/`). Subcategory names are in the frontmatter
   (`subcategory:`) — they don't form subfolders.
4. The file name is an ASCII-safe slug; the original slug and official
   URL (when present) are in the frontmatter (`slug:` / `source:`).

---

## Categories

Folders mirror the portal's category tree, using the en-US localized
category names (falling back to the original name when no localization
exists). Main areas include:

- **Listings** — creating/managing listings, photos, availability
- **Channel Managers / Calendars** — syncing Airbnb, Booking.com, Vrbo
  and other channels
- **Pricing** — rate models, minimum stays, price rules
- **Finance Tools / Payment Channels** — payments, Mercado Pago, Stripe
- **Owners Extranet** — owner statements and reports
- **Reservation Forwarding** — forwarding bookings between systems
- **App Center Partnerships** — third-party integrations (e.g. Besty AI)
- **Commercial Tools** — partner registration, suppliers
- **Email Templates / My Stays.net Administrative Area** — settings,
  users and templates

The full list with article counts is in the `## Structure` table of
`README.md` and in `catalog.json`.

---

## Updating the mirror

```bash
python update_docs.py              # everything (~963 articles)
python update_docs.py --dry-run    # preview changes only
python update_readme.py            # regenerate README from kb/
```

The sync tool uses the public Firestore REST API of the
`knowledge-hub-8987c` project (public web apiKey, no authentication):
categories list → `runQuery` for published, externally visible en-US
documents of portal `academy`. Document bodies already arrive as
pre-rendered Markdown in the `content` field.

## Notes

- Articles are a faithful mirror of the portal; when in doubt, the
  `source:` URL in the frontmatter is authoritative (a few newer
  documents have no source URL yet).
- Categories without an en-US localization fall back to the original
  (Portuguese) name for the folder; the English name, when available,
  is recorded in `catalog.json`.
- The Stays API documentation (not covered by this KB) lives at
  https://stays.net/external-api/.
