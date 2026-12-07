# Business Domain Template

Customize this file with your organization's datasets, business terminology, and KPI glossary. Works with any data source (SQL warehouse, CSV, spreadsheet, REST API, or MCP connector).

## 1. Defaults
- **Business Unit:** `[CUSTOMIZE]`
- **Language / Currency:** `en-US` / `USD ($)` (replace with e.g. `pt-BR` / `BRL (R$)` if needed)
- **Fiscal Calendar:** Standard calendar year (`Q1 = Jan-Mar`)

## 2. Priority Datasets / Tables

| Topic | Dataset / Table Reference | Key Metrics | Grain |
| :--- | :--- | :--- | :--- |
| Regional Sales | `analytics.regional_sales_summary` | `revenue`, `gross_margin_pct`, `yoy_growth_pct`, `orders_count` | `region`, `quarter` |
| Categories | `analytics.category_kpis` | `revenue`, `units_sold`, `avg_ticket`, `return_rate_pct`, `nps_score` | `category` |
| Channel Mix | `analytics.channel_mix_monthly` | `revenue`, `conversion_rate_pct`, `cac` | `month`, `channel` |
| Retention | `analytics.loyalty_cohort_metrics` | `active_customers`, `repeat_purchase_rate_pct`, `avg_ltv`, `monthly_churn_pct` | `loyalty_tier` |

## 3. KPI Definitions
- **Revenue (`revenue`):** Net revenue (compact currency in charts, full precision in tables).
- **Gross Margin (`gross_margin_pct`):** Gross margin percentage (`XX.X%`).
- **Conversion (`conversion_rate_pct`):** Conversion rate percentage (`X.X%`).
- **CAC (`cac`):** Customer acquisition cost (lower is better).
