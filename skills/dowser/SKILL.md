---
name: dowser
description: Read-only lookup for U.S. class action settlements, CPSC product recalls, credit card statement credits and perks, expiring loyalty points/miles, and birthday freebies. Use when the user asks whether they qualify for a settlement payout, whether something they own was recalled, what card credits or points are about to expire, or what birthday freebies are available. U.S.-only data; informational results with official links, never files claims or makes purchases. Public MCP endpoint, no account, no authentication.
---

# Dowser — Find the Money Hiding in Your Life

Dowser is a **read-only** MCP connector: open U.S. class action settlements, CPSC product recalls with refunds, unused credit card credits, expiring loyalty points, and birthday freebies, each with an official link.

**Scope note:** all data is U.S.-only (U.S. settlements, CPSC recalls, U.S. credit cards and chains). For a user outside the U.S., usefulness is limited — say so plainly instead of pretending otherwise.

## Tools (all readOnlyHint: true, destructiveHint: false, idempotentHint: true)

| Tool | What it answers | REST mirror |
|---|---|---|
| `search_settlements` | Which open U.S. class action settlements match the brands the user uses? Deadline, payout, proof needed, claim link. | `GET /api/v1/settlements` |
| `match_recalls` | Has anything the user owns been recalled in the last three years, and what is the remedy? | `GET /api/v1/recalls` |
| `card_benefits` | Which statement credits and perks on the user's cards reset soon and how do I use them? | `GET /api/v1/cards` |
| `points_expiry` | When do the user's miles and points expire, and what keeps them alive? | `GET /api/v1/points` |
| `birthday_freebies` | What do chains near the user give away on birthdays, and by when must they join? | `GET /api/v1/freebies` |
| `check_for_new` | What is new since the last check? One call for a weekly sweep. | `GET /api/v1/updates` |

Plus one MCP prompt, `find_my_money`, that walks through a full sweep.

## Endpoint

Public MCP endpoint (streamable HTTP, no authentication):

- `https://dowser-sooty.vercel.app/mcp`
- REST: `https://dowser-sooty.vercel.app/api/v1/*` — e.g. `GET /api/v1/settlements?brands=Apple,Ticketmaster&limit=5`
- Docs/OpenAPI: `https://dowser-sooty.vercel.app/docs`, `https://dowser-sooty.vercel.app/openapi.json`
- Rate limit: 60 requests/minute per client (HTTP 429 with Retry-After beyond that).

## How it works

- `data/settlements.json` — built daily from OpenClassActions.com + ClassAction.org.
- `data/recalls.json` — CPSC recalls API, 3-year window, daily snapshot + live top-up per request.
- `data/cards.json`, `data/programs.json`, `data/freebies.json` — hand-maintained catalogues, each entry with `last_reviewed`, `confidence`, and a verification URL.
- No database, no accounts, no stored personal data. Matching is a small TF-IDF index over titles, product names, and summaries.
- Inputs are brand, product, card and program names, a U.S. state, and a birthday month-day only.

## Rules for use

- **Informational only.** Every result links to the official settlement site, CPSC notice, card issuer, or brand page. Dowser never files claims, signs up for programs, or makes purchases — filing a claim or joining a program happens in the browser with the user's approval.
- **Verify before claiming.** Settlement data refreshes daily; card/points/birthday catalogues are hand-maintained and can go stale — open the `benefits_url` / official link and check before telling the user something is claimable.
- **U.S.-only.** Do not present U.S. settlements, recalls, or card perks as applicable to a non-U.S. user.
- **No credentials.** The public endpoint needs no account, API key, or login. Do not ask the user for any password, API key, cookies, or QR scan for Dowser. (The optional `DOWSER_API_KEYS` bearer gate is an operator-side setting for someone self-hosting the server, not something the user needs.)

## Status in this workspace

- Skill text only, installed 2026-12-10 from https://github.com/harris-ryder/dowser (MIT, 2★).
- The MCP server is **not** connected to this Muse configuration. Connecting it is a separate decision.
- Full upstream README is kept alongside this file as `README.md`.

<!-- 来源：https://github.com/harris-ryder/dowser，安装：2026-12-10，daily-muse-x-projects -->
