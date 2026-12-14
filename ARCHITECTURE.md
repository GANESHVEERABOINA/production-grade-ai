# Architecture decisions

## Choose by evidence

Read the repository's own setup, language versions, package manager, dependency graph, release constraints, running processes, configuration boundaries and data access before choosing a solution. Run `python3 scripts/pga.py inspect PATH` from the framework for local manifest hints. Inspect nested apps independently. Missing markers mean unknown. Read the scripts before executing them. Keep the existing language, lockfile and conventions when viable. Use the stack's supported tooling and verify actual command names.

| Evidence | Adaptation |
|---|---|
| package.json with React, Vue, Angular, Svelte, Astro or Next | Use the installed router, UI primitives, existing rendering mode, validation and build scripts. Inspect server and client module boundaries |
| Python manifest, requirements or lock | Inspect framework settings and the pinned interpreter. Use the existing environment manager, formatter, type checker, migration tool and test runner |
| go.mod or Cargo.toml | Prefer package or crate boundaries, explicit error returns, existing formatting, lint, test and build commands. Check cancellation and ownership |
| JVM, .NET, Swift or Dart manifests | Follow the checked-in project layout, supported SDK, platform lifecycle and native accessibility tooling. Review wrappers before execution |
| PHP or Ruby manifests | Use the host framework's request lifecycle, validation, escaping, session and migration APIs. Check queue workers separately |
| Static site or content repository | Validate links, metadata, HTML, accessibility and assets. Avoid introducing a client runtime or database without a requirement |

Default to a cohesive application with explicit modules and one deployment where feasible. Split services only for demonstrated independent scaling, reliability, ownership or regulatory boundaries. Document the operational cost, failure modes, interface versions and rollback in [a decision record](templates/decision.md).

## Client

Keep composition and route wiring in an app layer. Organize related features around their UI, request client, validation, state and tests. Share stable primitives, tokens and API types through a small public interface. Prevent cross-feature imports into private files and cyclic dependencies. Extract repeated behavior when a meaningful contract emerges. Avoid duplicating a control across pages or introducing global state for a local disclosure.

Use semantic HTML and progressive enhancement where possible. Store transient state in controls, shareable search in the URL and remote records in one cache with explicit invalidation. Scope cache keys by principal and tenant. Cancel stale queries. Preserve safe input across retries. Bound automatic retries to safe, idempotent operations. Use route-level error boundaries, accessible fallback and a recovery path. Keep authorization on the server.

Validate fields for usability and revalidate server-side. Handle cross-field errors and localized inputs. Use a typed schema where supported. Split heavy routes and defer expensive components. Reserve image dimensions and generate responsive formats. Preload selectively. Keep private data out of hydration payloads. For public pages use accurate titles, descriptions, semantic links, canonical URLs, social metadata and structured data that matches visible content. Specify target engines and capability fallbacks from user needs. Test history, refresh, slow connections and missing browser capabilities.

## Services and contracts

Use a clear path from transport through authorization, domain rules and storage. Keep framework-specific decoding in handlers, business invariants in services, queries in data access modules and external protocols behind adapters. Avoid empty layers for a small endpoint. Enforce validation on requests and return allowlisted response fields. Keep a versioned machine-readable API contract such as OpenAPI or an equivalent schema with request and error examples. Test older consumers before breaking a field. Announce deprecation, overlap versions and measure adoption.

Use bounded cursor pagination with a stable tie-breaker, allowlisted sorting and filters. Validate identity and object access before reading or mutating records. Handle domain errors centrally with stable status, safe code, field errors, trace ID and retry advice. Never return stack traces. Set deadlines and per-principal quotas, including sensitive operations. Cache only defined public or partitioned data, with bounded TTL and invalidation after commit. Keep private results out of shared caches.

Bind idempotency keys to principal, operation and normalized request hash. Atomically store outcome with the mutation, reject a reused key with different content and replay the original result for a safe retry. For slow jobs, use durable delivery, a queue only when needed, bounded retries with jitter, dead letter review and an idempotent consumer. Use a transactional outbox for side effects crossing a commit boundary. Emit structured, redacted logs and metrics. Fail readiness before draining active requests and closing pools during shutdown.

## Data

Map entities, ownership, expected cardinality and deletion policy. Store normalized money in minor units and an explicit currency, instants in UTC and user time zones separately. Use referential or equivalent document constraints, required fields, uniqueness, bounds and version checks. Enforce invariants at the storage boundary where possible. Use transactions for related writes, atomic conditional updates for counters and deterministic lock ordering. Retry transient conflicts within a deadline. Verify duplicate delivery and concurrent updates with a real disposable database.

Index measured predicates, joins and ordering, beginning with tenant scope where applicable. Capture query plans and row counts before and after. Bound page sizes, avoid N+1 access, use projections and batch reads. Cap total pooled connections across replicas below database limits with reserved administrative capacity. Set acquisition, statement and idle timeouts and watch saturation.

Classify data, minimize fields, restrict access, encrypt transport and sensitive storage, rotate keys and document retention, erasure, legal holds and backup expiry. Use a versioned [migration plan](templates/migration.md). Expand first, support mixed versions, backfill in restartable batches, compare counts and invariants, then contract after the rollback window. Never infer unknown business data. Test encrypted backups by restoring into an isolated environment.
