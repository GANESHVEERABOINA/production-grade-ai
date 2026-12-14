# Design decisions

Start by naming the user, the task they return for and the first action they should notice. Audit existing screenshots, tokens, brand rules, device constraints and accessibility feedback. Preserve a recognizable identity. Document changes in the design brief. Consult [application patterns](docs/application-patterns.md) before picking a visual direction.

## Foundations

- Choose one readable text family with robust fallbacks for all supported scripts. Add a display family only for a distinct brand role. Use tabular numerals for comparisons and monospace for code. Verify redistribution rights, ship license notices, subset by actual language coverage, serve WOFF2 locally when appropriate and test font failure and cumulative layout shift.
- Start with these roles, expressed in rem at the user’s chosen root size. Keep measure around 45–75 characters. Preserve heading order independent of visual size. Use sentence case for actions. Avoid tracking that impairs connected scripts.

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| Display | 2.5–4.5 | 700 | 1.08 | −0.03em |
| Page title | 2–3 | 700 | 1.15 | −0.02em |
| Section | 1.5–2 | 650 | 1.25 | −0.01em |
| Subhead | 1.125 | 600 | 1.35 | normal |
| Body and inputs | 1 | 400 | 1.55 | normal |
| Supporting text | 0.875 | 400–600 | 1.45 | normal |
| Short label | 0.8125 | 600 | 1.4 | 0.02em |

- Define primitive values, semantic roles and component variants in that order. [Token starter](design-system/tokens.css) supplies an editable baseline. Bind primary/on-primary, secondary/on-secondary, accent, text/muted, background/surface, border, focus, success, warning, info and error together. Never convey meaning with hue alone. Support explicit theme preference and OS fallback when both themes are supported. Test native inputs, elevated surfaces, selection and high contrast.
- Require WCAG 2.2 AA. Normal text needs 4.5:1 contrast, large text 3:1, necessary boundaries and state indicators 3:1. Maintain visible focus unobscured by sticky elements. Provide a skip link, landmarks, keyboard equivalents, alternatives to dragging and accessible authentication. Permit paste and password managers. Aim for 44px targets, observing the 24px AA minimum or documented spacing exceptions.
- Use the spacing scale 4, 8, 12, 16, 24, 32, 48 and 64px equivalents. Start with four columns, 16px gutters and 16px page padding. Expand to eight columns around 48rem, then twelve around 64rem with 24px gutters. Cap content near 80rem. Break when content requires it. Test 320, 390, 768, 1024 and 1440 CSS pixels, touch, zoom to 200% and reflow at 400%. Allow contained scrolling for genuinely two-dimensional data with a named keyboard region.
- Use one hairline border role. Use small radii for dense controls, moderate radii for panels and a pill only for distinct toggles or statuses. Reserve shadow for overlay elevation. Prefer whitespace and headings to repeated boxed sections. A gradient needs a purpose such as contrast over an image.
- Select one reviewed icon family per surface. Use 16/20/24px optical sizes and consistent stroke. Give icon-only controls accessible names. Hide decorative SVGs from the accessibility tree. Preserve attribution. Record creator, license, source, permitted uses and expiry for each asset. Use descriptive alternatives for content and empty alt for decoration. Provide intrinsic dimensions, art direction, responsive sources and safe crops. Load the likely LCP asset early and lazy-load below the fold.
- Use short opacity or transform transitions of 120–200ms for feedback. Avoid layout animation and surprise motion. Honor reduced motion and provide pause for automatic content. Distinguish hover, focus-visible, pressed, selected, pending and disabled states. No hover-only action may be essential. Show a reason for unavailable actions.

## Review and reuse

Use [component contracts](design-system/components.md) and [page flows](design-system/pages.md). Build native controls first. Keep a local gallery, component tests or existing Storybook stories for long labels, localization, denied access, loading, empty, error, success, high density, keyboard focus and contrast. Review rendered changes at each supported scale before accepting new snapshots. Do not introduce a component library until its accessibility, license, update model and stack fit are reviewed.
