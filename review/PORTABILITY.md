# Portable skill review

The exporter in tools/export_portable_skills.py creates 13 lightweight skill drafts in a new external directory using Python 3.11+. It does not modify installed skills or require third-party packages.

Run from a trusted checkout: python3 tools/export_portable_skills.py ../portable-skills-review

Run the verification suite: python3 -m unittest discover -s tests -v

These drafts replace mandatory framework-document references with concise independent guidance. They are not equivalent to the complete framework and do not include its installer, automated quality gates or reference handbook. Host compatibility and real application behavior remain unverified.

## Provenance and rights review

See docs/references.md for the 15 pinned upstream references and reported licenses. That document reports no upstream implementation, instructions, fonts or icons copied. This is a project assertion, not independent proof. The root LICENSE was absent at the reviewed base commit ba3687256dc43254ef5df9d5a0fa190a78184d84. No new license is granted by this review.

Before external redistribution, verify contributor rights, AI tool terms, copied or adapted material, required notices, and any asset-specific terms. Review MIT, ISC, Apache-2.0, OFL and CC-BY-SA obligations where applicable. Do not infer permission from public visibility. No commercial clearance or third-party platform approval is claimed.

No marketplace upload, account registration or payment arrangements are part of this branch.
