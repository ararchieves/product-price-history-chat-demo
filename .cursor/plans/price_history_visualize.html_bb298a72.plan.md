---
name: Price history visualize.html
overview: Add a standalone `visualize.html` that loads `data/products_data_cleaned.json` over HTTP, renders an NSTAR-style dashboard table with per-row price sparklines, and opens a `<dialog>` with a richer interactive chart for full history—driven entirely by [data/data_schema.json](data/data_schema.json) shapes (no need to open the large JSON in the editor).
todos:
  - id: scaffold-html
    content: Create visualize.html with sidebar/header/table/dialog skeleton, self-contained shadcn-style theme (CSS variables + orange accent), and CDN script tags for Chart.js + date-fns adapter + zoom plugin.
    status: completed
  - id: data-fetch-parse
    content: Fetch data/products_data_cleaned.json with loading state; Object.entries mapping; apply time-range (7D/30D/90D/All) and search filters on ASIN/title/brand.
    status: completed
  - id: table-render
    content: Render paginated table (~25 rows/page) with ASIN, Title, Brand, live_deals badges (overflow +N), Latest, Range, Changes, SVG sparkline from filtered history, Details button.
    status: completed
  - id: dialog-chart
    content: Open <dialog> on Details with ASIN/title/brand/latest/min/max/avg + live_deals badges; render full history via Chart.js with date-fns adapter and zoom plugin (tooltip + pan/zoom).
    status: completed
  - id: serve-note
    content: Add brief comment in HTML about requiring a local static server (e.g. python -m http.server) for fetch to work.
    status: completed
isProject: false
---

# Price history dashboard (`visualize.html`)

## Data shape (from schema only)

- **Root**: JSON object; keys are **ASIN** strings (see [scripts/clean_data.py](scripts/clean_data.py) writing `products_data_cleaned[asin]`).
- **Each product** ([data/data_schema.json](data/data_schema.json)):
  - `buybox_price_history`: `Array<[ISO8601 string, number]>`
  - `live_deals`: `Array<{ accessType, badge, dealType }>`
  - `title`, `brand`: `string | null`

All UI logic derives from these fields: latest price, min/max in the selected window, “changes” (e.g. count of adjacent samples where price differs), and chart series `(Date, price)`.

## Deliverable

- **Single file**: [visualize.html](visualize.html) at the repo root (so `fetch('data/products_data_cleaned.json')` is a short relative path).
- **No new build tooling** in this repo (there is no `package.json` today): vanilla HTML/CSS/JS only, optionally one extra `.css` file only if you later paste a trimmed theme file.

## Layout and UX (match your reference, keep scope demo-sized)

- **Chrome**: Left sidebar (brand “NSTAR”, nav placeholders), main area with breadcrumb-style header, title (e.g. “Product price history”), small **summary stat pills** (total ASINs, avg samples or avg price moves—computed client-side), **time range chips** (7D / 30D / 90D / All), **search** filter on ASIN/title/brand.
- **Table**: Columns such as **ASIN**, truncated **Title**, **Brand**, **Live deals** (small badges from `live_deals[].badge`, max 1–2 visible + "+N" overflow), **Latest** price, **Range** (min–max in filter window), **Changes** (derived: count of adjacent samples where price differs), **Sparkline** (inline SVG), **Details** (opens dialog). Visual language: light shell, subtle borders, **orange accent** for primary actions and series (aligned with your screenshot), readable density—not a maximalist marketing site.
- **Pagination**: simple client-side pagination (e.g. 25 rows/page) with prev/next + page indicator, since the dataset can have many ASINs. Filter/search reset to page 1.

**Frontend-design skill (applied with restraint):** avoid “generic purple gradient” slop, but since you asked for **similarity to the existing dashboard**, use a **professional analytics** direction: a non-Inter pairing (e.g. **Lexend** or **Source Sans 3** for UI copy + slightly stronger **display** for the page title via Google Fonts `link`), CSS variables for spacing/radius/colors, one restrained **page-load stagger** (opacity/transform + `animation-delay` on rows). No heavy particle effects for a demo.

## Charts

| Context | Implementation |
|--------|----------------|
| **Table sparkline** | Pure **SVG** `<polyline>` or path in a fixed viewBox; normalize X from filtered timestamps and Y from filtered prices; stroke uses accent; optional faint area fill under the line. Keeps the table fast and dependency-free. |
| **Dialog: full history + hover** | **Chart.js** loaded from CDN, with `chartjs-adapter-date-fns` (time scale) and `chartjs-plugin-zoom` (wheel zoom + drag pan). Crosshair tooltip shows timestamp + price. Sparklines stay vanilla. |

Use native **`<dialog>`** for the detail panel: backdrop, `showModal()`, Escape to close, and focus the close button on open. Dialog also shows: ASIN, title, brand, latest/min/max/avg price for the full series, and any `live_deals` badges.

## Loading the JSON (important)

Browsers block `fetch()` to local files from `file://`. **Run a static server from the repo root**, for example:

`python -m http.server 8080`

then open `http://localhost:8080/visualize.html`.

Document this in a short HTML comment at the top of the file.

## Theme (self-contained)

Decision: skip `globals.css` for this milestone. Implement a self-contained shadcn-style theme inside `visualize.html` via CSS variables that mirror common shadcn tokens — `--background`, `--foreground`, `--card`, `--muted`, `--muted-foreground`, `--border`, `--primary` (orange accent matching the screenshot), `--primary-foreground`, `--radius`. This gives a close visual match to the reference dashboard without any build step. If pixel-perfect alignment with other pages is needed later, the variable block is a single drop-in to swap.

## Alternatives (if you outgrow one HTML file)

- **Vite + React + your existing shadcn components**: best if this becomes a real product surface (routing, data virtualization for huge tables).
- **Observable Notebook / Quarto**: great for analytics demos with less custom layout work.

For “share a demo quickly,” **single HTML + local server** remains the best fit.

## Files touched

| File | Action |
|------|--------|
| [visualize.html](visualize.html) | **Create** — layout, table, filters, fetch/parse, sparkline SVG, dialog, CDN chart in dialog, theme CSS block or link. |

No changes required to Python or JSON for this milestone.

## Implementation order

1. HTML skeleton: sidebar + header + table + empty dialog + CDN script tags for Chart.js, date-fns adapter, and zoom plugin.
2. Self-contained shadcn-style theme via CSS variables + layout to approximate your dashboard.
3. `fetch` + parse: `Object.entries(json)` → in-memory array of row models; apply time-range + text filter; loading state while fetching.
4. Render table body (paginated, ~25/page); per row build sparkline path from **filtered** history; render live_deals badges with overflow "+N".
5. Wire row click / "Details": populate dialog (ASIN, title, brand, latest/min/max/avg, live_deals badges), render full series in Chart.js with date-fns adapter + zoom plugin, wire close.
6. Edge cases: empty history, single point, null title/brand, very long titles (ellipsis + `title` attribute), no live_deals.

```mermaid
flowchart LR
  subgraph load [Load]
    JSON[data/products_data_cleaned.json]
    Fetch[fetch in browser]
    JSON --> Fetch
  end
  subgraph model [Client model]
    Rows[Row models per ASIN]
    Filter[Time range and search]
    Fetch --> Rows
    Rows --> Filter
  end
  subgraph ui [UI]
    Table[Table plus SVG sparklines]
    Dialog[dialog plus CDN chart]
    Filter --> Table
    Table -->|click Details| Dialog
  end
```
