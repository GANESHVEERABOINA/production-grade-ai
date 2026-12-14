# Component contracts

Expose small typed or documented interfaces. Keep one source of truth for selection. Accept content, status, labels and event callbacks independently of network access. Use native semantics unless implementing a complete established pattern. Include the relevant examples in the host's existing test runner.

| Component | Rendering and interaction contract | Verification |
|---|---|---|
| Header and navigation | Named navigation, current-page link, skip target, stable height and compact layout | Tab from skip to content. Check deep links and sticky header focus |
| Footer | Group help, account and legal links by purpose. Use a contentinfo landmark | Verify every URL and wrap long contacts |
| Sidebar | Preserve active section and expansion. Keep collapsed labels accessible | Resize, navigate back and verify active state |
| Mobile navigation | Use an expanded disclosure or modal drawer. Lock background only when modal | Close on selection or Escape. Restore trigger focus |
| Search and autocomplete | Label search, debounce requests, discard stale responses. Use a combobox and associated listbox for selectable suggestions | Test arrows, Enter, Escape, IME, blank query and out-of-order responses |
| Breadcrumbs | Labeled navigation and ordered list. Mark the current item | Verify hierarchy and wrapping under zoom |
| Mega menus and dropdowns | Use disclosure buttons with expanded state for links. Use menu semantics only for complete command menus | Test touch, keyboard, focus departure and pointer movement across gaps |
| Buttons and icon buttons | Buttons perform actions. Links navigate. Declare form type, accessible name and pending semantics | Check Enter, Space, double submission and disabled reason |
| Inputs and forms | Visible names, autocomplete, hints and errors linked by ID. Preserve nonsecret values. Focus the first invalid field or summary | Check required, malformed, server and timeout errors, autofill and retry |
| Checkbox and radio | Native controls, group legends, large labels. Use indeterminate only for partial selection | Verify label clicks, arrows, Space and submitted values |
| Cards and product cards | One primary destination. Keep save and quick actions separate. State price, stock and variant in text | Check nested interaction avoidance, unavailable stock, image failure and long names |
| Data tables | Caption, scoped headers, named sort controls, aria-sort and bounded scroll or labeled rows | Verify keyboard scrolling, screen reader associations and wide translated values |
| Pagination | Named links with current-page status. Preserve filters and search | Test first, last, invalid and shrinking page counts |
| Filters and sorting | Use labeled selections, clear all, result count and URL state | Reload, navigate back, combine facets and handle zero results |
| Tabs | Associate tabs and panels, roving focus, keyboard arrows and selected state | Check Home, End, orientation and focus on panel removal |
| Accordions | Use details/summary or heading buttons with expanded state and controlled IDs | Toggle with keyboard. Keep focus outside hidden content |
| Modals and confirmations | Labeled dialog, initial focus, inert background and focus restoration. State destructive impact and default to safe choice | Test Escape, cancel, double confirm and failed requests |
| Drawers | Name the region or dialog. Keep close and primary actions visible above keyboards | Test long content, resize, scroll containment and background behavior |
| Tooltips | Supplement the accessible name on hover and focus. Avoid interactive content inside | Check Escape, persistence and pointer movement |
| Toasts | Polite live region for status. Reserve alerts for urgent failures. Persist essential recovery actions | Test repeated events, dismissal and focus stability |
| Badges | Text and optional shape communicate state with adequate contrast | Check grayscale, large counts and localization |
| Charts | Include a plain-language trend and equivalent accessible values or table. Distinguish series beyond color | Check keyboard data access, missing periods, zero values and dark contrast |
| File upload | Labeled native picker, limits, progress, cancellation and safe previews. Validate again server-side | Test keyboard upload, rejected type or size, interrupted transfer and cleanup |
| Loading and skeletons | Reserve final dimensions. Mark region busy and hide purely visual placeholders | Simulate slow responses, cancellation and reduced motion |
| Empty state | Distinguish a first visit, no results and missing permissions. Offer one useful action | Check clearing filters and denied roles |
| Error state | Explain what failed and what is safe to retry. Include a safe reference for support | Test offline, partial failures and exhausted retries |
| Success state | Confirm the actual server outcome and provide next steps | Test refresh, duplicate events, delayed settlement and navigation |
