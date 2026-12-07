<p align="center">
  <img src="docs/assets/hero-banner.svg" alt="Dashboard Design Skills" width="100%" />
</p>

<p align="center">
  <a href="https://agentskills.io/"><img src="https://img.shields.io/badge/Standard-Agent%20Skills-2563EB?style=for-the-badge" alt="Agent Skills" /></a>
  <a href="https://github.com/pbakaus/impeccable"><img src="https://img.shields.io/badge/Craft-Impeccable-FFB900?style=for-the-badge&logoColor=141207" alt="Impeccable Craft" /></a>
  <img src="https://img.shields.io/badge/Assets-Inline%20SVG%20(Zero%20CDN)-10B981?style=for-the-badge" alt="Inline SVG Zero CDN" />
  <img src="https://img.shields.io/badge/Data-Source%20Agnostic-8B5CF6?style=for-the-badge" alt="Data Source Agnostic" />
</p>

Turn any structured dataset (SQL, CSV, JSON, spreadsheets, or MCP connectors) into a **branded, interactive Canvas dashboard** without fighting strict CSP sandboxes or walls of prose.

## Workflow

![Dashboard Design Workflow](docs/assets/workflow-xyz.svg)

## <img src="docs/assets/impeccable-logo.svg" alt="Impeccable" width="22" height="22" align="absmiddle" /> Interactive & Visual Craft

Grounded in **[Impeccable](https://github.com/pbakaus/impeccable)** (`tabular-nums`, crisp hierarchy, light/dark harmony, zero AI slop):

- **Clickable KPI Cards + Sparklines:** 3-4 headline metrics; clicking a card focuses the main chart.
- **Metric & View Switchers:** Toggle `Revenue` | `Share %` | `Conversion` | `CAC` and `Trend` | `Comparison` | `100% Share` in place.
- **Synchronized Cross-Filtering:** Click any bar, legend, or pill to filter every widget together, with a compact `Clear filters` chip.
- **Quick Compare (A vs. B) & Click-to-Inspect:** Side-by-side period/segment deltas plus an uncluttered row detail drawer.
- **Sortable Table & Discreet Export Bar:** Search, inline share bars, hover deltas, collapsible `Query / Data` drawer, and CSV export.

## Bundled Inline SVG Kit (`skills/dashboard-design/assets/`)

![Bundled Inline SVG Asset Kit](docs/assets/assets-preview.svg)

## Quick Start

1. **Domain (`skills/dashboard-design/DOMAIN.md`):** Set your business unit, locale/currency, datasets, and KPI formulas.
2. **Design (`skills/dashboard-design/DESIGN.md`):** Swap your brand hex palette and pick which interactive controls to enable.
3. **Logo (`skills/dashboard-design/assets/logo.svg`):** Drop in your inline vector SVG logo (no external URLs).

```bash
make test     # Validate skill metadata, inline SVGs, and portability
make package  # Build dist/dashboard-design.zip for Agent Skills upload
```

## Inspiration

- <img src="docs/assets/impeccable-logo.svg" alt="Impeccable" width="16" height="16" align="absmiddle" /> **[pbakaus/impeccable](https://github.com/pbakaus/impeccable)** ([impeccable.style](https://impeccable.style)): Visual craft floor & anti-pattern rules
- **[anthropics/knowledge-work-plugins (`build-dashboard`)](https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills/build-dashboard)**: Standalone interactive HTML dashboard skill
- **[openai/plugins (`build-web-data-visualization`)](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization)**: Web data visualization skill reference
