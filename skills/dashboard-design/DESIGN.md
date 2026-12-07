# Brand Identity, Visual Assets & Impeccable Dashboard Spec

Customize the files in `assets/` and the palette below for your organization. Grounded in **Impeccable** visual craft principles (clear hierarchy, crisp contrast, generous whitespace, zero AI slop) while staying flexible so the host Canvas adapts cleanly to any dataset.

## 1. Bundled Visual Assets (`assets/`)
Embed every asset **inline** from `assets/` (never use external image URLs or external web fonts, because Canvas sandboxes block external network requests).

| Asset File | Role & Placement |
| :--- | :--- |
| `assets/logo.svg` | Main brand logo in the top-left of the dashboard header (`height: 36px; width: auto`), separated by a subtle divider from the title and active period pill. Replace with your company SVG. |
| `assets/logo-mark.svg` | Compact brand emblem for the footer attribution badge, detail drawer header, or a faint decorative watermark (`opacity: 0.05`). |
| `assets/impeccable-badge.svg` | Impeccable craft mark (`16px`) for the subtle design-system badge in the header or footer. |
| `assets/header-accent.svg` | Subtle geometric contour art positioned at the top-right background of the header card (`position: absolute; right: 0; top: 0; pointer-events: none`). |
| `assets/empty-state.svg` | Friendly spot illustration (`height: 110px`) shown whenever active cross-filters match zero rows, paired with a one-click reset button. |
| `assets/icons.svg` | Inline `<symbol>` sprite (embed once hidden at top of `<body>` and reference with explicit `width`/`height`, e.g. `<svg class="icon" width="16" height="16" aria-hidden="true"><use href="#icon-..."/></svg>`): `icon-revenue`, `icon-margin`, `icon-conversion`, `icon-cac`, `icon-trend-up`, `icon-trend-down`, `icon-ecommerce`, `icon-app`, `icon-store`, `icon-consultant`, `icon-leaf`, `icon-region`, `icon-sql`, `icon-csv`, `icon-compare`, `icon-external`, `icon-reset`, `icon-inspect`. |

**Icon Sizing Guardrail:** Always include explicit `width` and `height` attributes (`14` in filter/reset pills, `16` in buttons/headers, `18` in KPI cards) plus `svg.icon { flex-shrink: 0; display: inline-block; }` on every `<svg><use .../></svg>` so browsers never fall back to `300x150px`.

## 2. Palette & Surface Harmony
- **Primary Accent:** `#2563EB` (Brand Blue)
- **Secondary Accent:** `#0EA5E9` (Sky Blue)
- **Tertiary Accent:** `#10B981` (Emerald)
- **Additional Series:** `#8B5CF6` (Violet), `#F59E0B` (Amber), `#EC4899` (Rose)
- **Positive / Negative Deltas:** `#16A34A` / `#DC2626`
- **Impeccable Craft Floor:** Inherit the host sans-serif typography, enforce `font-variant-numeric: tabular-nums` on every number, keep airy surfaces with crisp `1px` borders and generous whitespace (respecting host light/dark mode cleanly), and avoid nested card-in-card clutter or walls of text.

## 3. Interactive & Visual Craft Features
Apply the controls below whenever supported by the loaded dataset dimensions (skip any control that has only one value):

1. **Clickable KPI Cards with Micro-Sparklines:** Show 3-4 headline KPIs with matching icons from `assets/icons.svg`, `tabular-nums`, period-over-period delta pills, and a compact inline sparkline for time-series datasets. Clicking a KPI card focuses or switches the main chart to that metric.
2. **Hero Chart with Metric & View Switchers:** Use compact segmented pill controls to switch metrics (e.g., `Revenue` | `Share %` | `Conversion` | `CAC`) and chart modes (`Trend` | `Comparison` | `100% Share`) inside one clean hero card instead of stacking duplicate charts.
3. **Synchronized Click Cross-Filtering:** Clicking a chart bar, legend item, or dimension pill (with icons from `assets/icons.svg`) filters all KPIs, charts, and table rows together, revealing a compact one-click reset chip (`Clear filters`) on the same filter row whenever active.
4. **Quick Compare (A vs. B):** Provide a compact selector to compare two periods or two segments side by side with live JavaScript-computed absolute and percentage deltas.
5. **Click-to-Inspect Detail Panel:** Clicking a table row or segment opens a clean detail drawer/panel (trend, share of total, delta vs. average) while keeping the main canvas uncluttered.
6. **Sortable Table & Rich Tooltips:** Add quick search, column sorting, and subtle inline share bars to the detail table; show formatted value, share of total, and period delta in hover tooltips.
7. **Discreet Data & Export Bar:** Place `Query / Data` (opens a modal/drawer with the exact source query or schema + one-click copy) and `CSV` (export or copy) neatly in the header action bar.
