# Application patterns

Select the closest user task and combine patterns when justified. Document which constraints matter. Reuse the project's visual language. Apply [page patterns](../design-system/pages.md) selectively.

| Application | Visual priorities | Architecture and verification |
|---|---|---|
| E-commerce | Distinct product photography, price hierarchy, clear stock and direct purchase actions | Commerce contract below. Test anonymous and account journeys |
| SaaS | Quiet work area, task-first navigation and visible account context | Tenant-scoped queries and cache keys, entitlements and billing lifecycle. Test workspace changes and expired subscriptions |
| Enterprise | Compact structured forms, readable long sessions, predictable bulk review | Explicit approval state machine, audit history, SSO and concurrency checks. Verify partial failure and reversible actions |
| Admin dashboard | Comparable units, critical exceptions and clear action priority | Scope by role. Verify denied API access, data freshness, auditability and keyboard access to details |
| Business website | Brand typography, clear offer, proof and verified contact channel | Prefer static or server-rendered delivery. Test form delivery, spam protection, local SEO and consent |
| Portfolio | Let work samples determine the palette, pacing and scale | Static publishing, optimized media and attributable case studies. Verify deep links and rights |
| Education | Readable lessons, consistent progress, accessible transcripts and captions | Protect learner data. Resume checkpoints and verify policy for minors, offline recovery and assessment feedback |
| CMS | Distinguish edit, preview and published surfaces | Sanitize content, version drafts, enforce publishing permissions. Verify preview isolation and rollback |
| Booking | Date and time legibility, locale, cost and cancellation visibility | Authoritative availability, bounded holds, time zone and daylight saving rules. Race competing requests and reconcile failures |
| Mobile-first web | Prioritize reachability, single-column tasks and progressive disclosure | Design for interrupted networks, safe areas and on-screen keyboards. Test resume, stale data, orientation and weak connections |

## Commerce contract

1. **Discovery.** Define stable canonical slugs, category and activity facets, taxonomy owners, image rights and meaningful alternatives. Preserve search, filters, sorting and pagination in the URL. Test unavailable stock, empty queries, stale prices and no results.
2. **Selection.** Model variants with unique SKU and size or color selection. Expose price, currency, stock, fit, care and delivery. Match photos to the variant. Handle unavailable combinations and provide keyboard-accessible galleries. Never invent stock for legacy merchandise.
3. **Wishlist and bag.** Associate saved items with the correct user. Key lines by variant. Bound quantities, isolate guests, merge exactly once on sign-in and recalculate availability and totals server-side. Preserve intent across authentication and failed requests.
4. **Inventory.** Track on-hand and reserved units under nonnegative constraints. Atomically reserve only where available units cover the request. In one transaction record a unique reservation and expiry, update stock and append history. Release once on cancellation, timeout or failed checkout. Convert once on fulfillment under the documented stock model. Test the last-item race, expired holds, retries, replenishment and late settlement.
5. **Checkout.** Authorize addresses, recompute discount eligibility, shipping, tax and totals with deterministic rounding. Snapshot prices and bind an idempotency key to the user and request. Reserve limited coupons with inventory or compensate failures. Display the total before confirmation.
6. **Payment and orders.** Follow [payment controls](../SECURITY.md). Separate payment, shipment and refund state machines. Treat timeouts as unknown pending reconciliation. Never dispatch based on client state alone. Verify webhook replay, duplicate submit, order tracking, support, cancellation, returns and refund reconciliation.
7. **Accounts and administration.** Enforce order ownership and address privacy. Separate merchandising, stock, fulfillment, support and finance permissions. Audit product creation, adjustments and price edits with reason and actor. Review low-stock and incomplete variants. Keep demo orders isolated from settlement and analytics.
