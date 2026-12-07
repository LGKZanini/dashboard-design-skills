---
name: dashboard-design
description: >-
  Data-source-agnostic interactive dashboard design skill for AI Agents and
  Canvas runtimes. Grounds business context via DOMAIN.md, verifies full
  datasets without interpolation, and builds branded interactive dashboards
  using Impeccable-inspired visual craft (DESIGN.md) and sandbox-safe inline
  SVG assets (assets/*.svg). Use whenever the user asks to visualize metrics,
  build an executive dashboard, analyze KPIs, compare periods or segments, or
  explore structured data (SQL results, CSV, JSON, spreadsheets, or API/MCP
  connectors). Do not use for plain prose documents or data modification tasks.
version: "1.0.0"
---

# Dashboard Design Skill

Read `DOMAIN.md`, `DESIGN.md`, and the inline SVGs in `assets/` (`logo.svg`, `logo-mark.svg`, `impeccable-badge.svg`, `header-accent.svg`, `empty-state.svg`, `icons.svg`) before building the dashboard.

```text
User Prompt -> Skill -> Stage X (DOMAIN.md + Context Framing) -> Stage Y (Full Rows + JS Recalculation) -> Stage Z (Interactive Canvas + DESIGN.md + Impeccable Craft)
```

## Stage X: Business Domain Framing

1. Read `DOMAIN.md` for business unit context, default language, currency, fiscal calendar, priority datasets, and KPI formulas.
2. Frame the analytical question cleanly with explicit date ranges, dimensions, and read-only scope. Refuse any write/mutation request.
3. Retrieve or inspect the relevant dataset from whichever source is active in the session (uploaded CSV/JSON/spreadsheet, SQL query result, API payload, or connected data tool).

## Stage Y: Full Data Grounding & Verification

1. Load **100% of available rows** before computing KPIs or rendering visuals (never build summaries from truncated previews).
2. Embed the raw dataset once in JavaScript and recalculate totals, shares, rankings, and period-over-period deltas dynamically from those rows so KPIs, charts, and tables never disagree.
3. If periods or categories are missing from the requested range, state the gap explicitly and never interpolate or fabricate rows.

## Stage Z: Interactive Canvas Dashboard (Impeccable Design Craft)

Use the host's native interactive Canvas capabilities to build a clean, uncluttered dashboard grounded in the verified dataset:

1. Embed the bundled inline SVGs from `assets/` (`logo.svg`, `header-accent.svg`, `impeccable-badge.svg`, `icons.svg` with explicit `width`/`height` on every `<use>` icon, plus `empty-state.svg` and `logo-mark.svg` where relevant).
2. Apply the brand palette, typography discipline, and interactive craft features from `DESIGN.md` (clickable KPI cards with micro-sparklines, metric/view switchers, synchronized cross-filtering, quick A vs. B compare, click-to-inspect detail panel, sortable table with inline share bars).
3. Keep data provenance accessible in a discreet header bar: view/copy the underlying query or dataset schema in a modal/drawer and provide one-click CSV export/copy.

### Response Rules
- Never fabricate numbers; ground every KPI, delta, and chart point in the loaded rows.
- Match the user's language and currency (`pt-BR` / `BRL` when asked in Portuguese, `en-US` / `USD` in English, or per `DOMAIN.md`).
- Lead the chat reply with the direct analytical takeaway and **bold key numbers** before summarizing interactive views.
- Never leak internal tool plumbing or sandbox mechanics into user-facing prose.
