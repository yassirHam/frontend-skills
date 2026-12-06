---
name: period-compare-dashboard
description: "Interactive data sections where the user picks a year and a month (or compares two years) and every chart and measure follows. Use for climate, energy, sales or sensor dashboards built with React + Recharts, especially with hourly series and incomplete current-year data. Covers a picker that is itself a mini chart, year heatmaps with click-to-select month, measures with animated values and deltas, toggleable legends, brush zoom, clickable bars, and honest handling of partial data."
---

# Period-compare dashboard

## State

One shared `{ year: 2025 | 2026 | "compare", month: -1..11 }` lifted to the page and passed to every section that shows time. Changing it in one section changes it everywhere. `month = -1` means the whole year.

## The picker is a chart

```
[2025] [2026] [●● Comparer]                         ← / → to change month
[Année][▮▯ Jan][▮▮ Fév] ... [▮▯ Déc]
```

Each month button holds one 6 px bar per visible year (height = monthly mean). The user sees the shape of the year before clicking. `role="radiogroup"`, roving `tabIndex`, arrow keys. Make it `sticky` under the nav with an **opaque** background and a shadow; a translucent sticky bar lets charts show through and reads as broken.

## Heatmap year view

Canvas 365 × 24 (one pixel per hour, `image-rendering: pixelated`), colour ramp per variable. Hover shows the exact hour's values; click selects the month. When a month is selected, dim the rest with two overlay divs and outline the month. Hours not yet measured: a faint hatch, and a label "Mesures jusqu'au 5 déc."

## Measures

```tsx
<Measure label="Heures > 28 °C" value={main} compare={{ value: other, label: "2025" }} goodWhen="down" bar={main / hours} />
```

- Value eases to its new number (`requestAnimationFrame`, 650 ms, cubic out; instant under reduced motion) so changes are visible.
- Delta badge with an arrow; colour by meaning (`goodWhen` up/down), neutral for plain differences like temperature.
- Optional thin bar for shares (hours over threshold / hours in period).

## Charts

- Month view: hourly lines, one per year (second year dashed), `Brush` under the chart for zooming into days. A daily min–max range bar chart next to it (`dataKey` returns `[min, max]`).
- Year view: monthly bands (min–max area) + mean lines; in compare mode a diverging bar chart of the difference (warm colour above 0, cool below).
- Bars and points are clickable: `onClick={(s) => s.activeTooltipIndex !== undefined && onMonth(s.activeTooltipIndex)}`; highlight the selected month with `Cell` opacity and others at 0.3.
- Legends are buttons (`aria-pressed`) that hide/show series. Keys must be the full series id (`s22025`), not a prefix, or toggling one year cannot be undone. Reset defaults when the mode changes (compare starts with fewer series).
- Tooltips: one shared component, values in tabular numerals with units.

## Partial and filled data

- Statistics use only real hours. A model that needs a full year may fill missing hours from another year; mark those hours, exclude them from period figures, and say so next to the figures ("2026 : chiffres limités aux heures mesurées, jusqu'au 5 déc., 23 h").
- Skip incomplete months in monthly bars rather than drawing a short bar that reads as a real low value.

## Verify

Playwright script: select a year, a month, compare; screenshot each section; assert no console errors. Look for overlaps between the sticky picker and chart titles.
