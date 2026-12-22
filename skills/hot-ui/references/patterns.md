# Patterns to copy

Paths are under `workspaces/`. Checked against `main` on 2026-12-22. Open the file before copying: it is the truth, this is the index.

## Components

`kit.py list` gives the live list. What to pick:

| Need | Use | Notes |
|---|---|---|
| Action | `Button` | One `default` per screen, `outline` for the rest, `ghost` in rows and toolbars, `destructive` for deleting. `size="sm"` in toolbars, `icon-sm` for icon only (add `aria-label`). Icons take `data-icon="inline-start"` |
| Status word | `Badge` | `secondary` normal, `outline` needs a look, `destructive` blocked. Always a word, not only a colour |
| Message in the page | `Alert` | `variant="destructive"` for errors |
| Rows of data | `Table` | Inside its own scroll region |
| Record details, or a form beside a list | `Drawer` | Keeps the list in view. The default for "click a row" |
| Short decision or confirmation | `Dialog` | |
| Pick one | `Select` | Pass `items` so the trigger shows the label |
| Pick several, or choose columns | `CheckboxMenu` | `dto/.miso/views/_data-controls.tsx`; needs popover, checkbox, input |
| Sections in one view | `Tabs` | Not for moving between screens: use `focusTab` from `miso` |
| Search box with an icon | `InputGroup` | Debounce with `useDebouncedValue` (`_data-controls.tsx`) |
| Labelled form field | `Field` | `ibtikar/.miso/ui/field.tsx` |
| Explanation on hover | `Tooltip` | Needs `TooltipProvider` at the view's root |
| Chart | `ChartContainer` + recharts | Colours `var(--chart-1)` to `var(--chart-5)` |
| Search and pick from a long list | `combobox` | Registry only so far; `kit.py docs combobox` |
| On or off | `switch` | Registry only so far. `Checkbox` when it is one of several |
| Actions behind a "..." button | `dropdown-menu` | Registry only so far |
| Loading | `Skeleton` | `Spinner` only inside a button or for a small wait |

Menus, dialogs and tooltips must go through `ScopedPortal` (the kit's versions do), or they lose the space's styles.

`card` has two versions and no majority. The standard is the one in `ideas`: it uses the theme's border token.

## Page

For a list or work view: fixed header, content scrolls below. Follow `magic-button/.miso/views/events.tsx`.

```tsx
<div className="flex h-full w-full flex-col bg-background text-foreground">
  <header className="flex flex-wrap items-center justify-between gap-3 border-b border-border px-6 pt-5 pb-4">
    <div className="flex flex-col gap-0.5">
      <h1 className="text-base font-medium">Events</h1>
      <p className="text-sm text-muted-foreground">One line on what this is.</p>
    </div>
    <Button>Create event</Button>
  </header>
  <div className="flex min-h-0 flex-1 flex-col px-6 pt-4 pb-6">…</div>
</div>
```

For a dashboard: one scrolling page, header without a border. Root `h-full w-full overflow-auto bg-background text-foreground`. Follow `management/.miso/views/check.tsx`.

Several sections in one view: `dto/.miso/views/data.tsx` (header, then `Tabs`).

## States

| State | Do | Follow |
|---|---|---|
| Loading | Skeleton rows in the shape of the content (`h-9 w-full` for table rows) | `magic-button/.miso/views/events.tsx` |
| Empty | One muted sentence, centred, `py-16`, and the button that fixes it | same file |
| Error with retry | `LoadFailed({ text, onRetry })`: destructive `Alert` with a small outline button | `dto/.miso/views/_data-shared.tsx` |
| Failed refresh | Keep the old content, message above it | `useLoad` in `newsletter/.miso/views/_ui.tsx` |

Three versions of `LoadFailed` exist, with different buttons ("Retry", "Try again", "Reload the page"). Use the `dto` one for new work, with the button text "Try again".

## Lists

- Paging: `PageSizeSelect` and `PaginationControls`, `dto/.miso/views/_data-shared.tsx`
- Filters, column picker, remembered choices, CSV download: `dto/.miso/views/_data-controls.tsx`
- Row opens a drawer: `cvr-funds/.miso/views/_entity-drawer.tsx`
- Counts and labels: `@miso/dto-core/list-count`, `@miso/dto-core/labels`

## KPIs

- Tile with target, pace bar, trend and comparison: `Tile` and `Figure`, `partnerships/.miso/views/_tile.tsx`
- Date range picker shared by a dashboard's views: `useRange` and `RangePicker`, `management/.miso/views/_range.tsx`
- The rules behind them (pace, exact and short values): `@miso/dto-core/kpi`. Never recompute pace in a view.
- `_tile.tsx` colours "watch" amber and "no target" sky, because the theme has no token for them. Keep that mapping if you copy the tile; don't use those colours elsewhere.

## Widgets

A widget never scrolls and never cuts anything off. Copy `management/.miso/widgets/_fit.tsx` and start from:

```tsx
<WidgetCard title="Partners" subtitle="Signed this edition">
  <FitRows items={rows} keyOf={r => r.id} renderRow={r => <Row {...r} />} />
</WidgetCard>
```

- `FitRows`: as many equal-height rows as fit, then "+N more"
- `WidgetNote`: the error or empty message
- `useBox`: the measured size, when the layout must change with it
- Bars with labels: `BarList`, `management/.miso/widgets/_bar-list.tsx`
