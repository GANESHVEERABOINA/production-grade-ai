# Page patterns

Choose only relevant routes. For each, specify the entry point, primary task, exit path, permissions, document title, primary heading, data states, narrow layout and evidence. Respect existing URL conventions. Exclude private and transactional pages from indexing. Use approved legal and factual content.

| Page | Essentials | Acceptance example |
|---|---|---|
| Landing | Audience-specific proposition, evidence and one main action | A first-time visitor can explain the offer and continue |
| Home | Orient returning users, primary destinations and recent context | An empty account still has a useful next step |
| Login | Identifier, password manager support, safe errors, return destination and recovery | Reject external return URLs and restore a safe internal path |
| Registration | Minimum fields, inline feedback and terms when required | Retry does not create duplicate accounts |
| Forgot password | Identifier, generic acknowledgement and cooldown | Existing and unknown accounts get equivalent responses |
| Reset password | Expiring single-use proof, password rules and reauthentication | Used and expired links offer a fresh request |
| Email verification | Clear pending, verified and expired states with controlled resend | Reload is safe and repeated requests are bounded |
| Profile | Personal data, edit rights, progress and saved confirmation | Rejected edits keep valid changes and announce errors |
| Account settings | Group preferences, security and destructive actions | Sensitive changes require recent authentication |
| Dashboard | Task queue, meaningful metrics, scope and timestamp | Distinguish zero activity from failed data |
| Admin dashboard | Scoped navigation, audit trail and reversible controls | Denied roles receive server rejection even at a direct URL |
| Search results | Query, count, facets, sort, pagination and recovery | Shared URLs reproduce the same criteria |
| Contact | Verified channels, expected response and minimal form | Failed delivery never reports success |
| About | Credible purpose, provenance and relevant next step | Claims and media rights are verified |
| FAQ | Scannable questions, deep links and escalation | Keyboard and direct anchors expose answers |
| Privacy | Data categories, purpose, retention, rights, contacts and revision | Owner confirms content matches actual collection |
| Terms | Scope, obligations, cancellation policy, effective date and contact | Approved version remains accessible before agreement |
| Unauthorized | Differentiate an expired session from insufficient access without disclosure | Signed-out users can return safely. Denied users see no private data |
| 404 | Original context, search or home and proper HTTP status where supported | Unknown deep links have an accessible recovery |
| 500 | Safe error, correlation ID, retry rules and support | No stack, secret or duplicate write appears |
| Maintenance | Status, scope, last update and next check | Use HTTP 503 with Retry-After when meaningful and provide accessible updates |
