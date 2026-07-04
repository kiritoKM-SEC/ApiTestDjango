## 2025-05-15 - Aligning API Documentation with Implementation
**Learning:** In projects using drf-spectacular, documentation-code mismatches (like set literals in response schemas or incorrect field examples) are critical DX issues. Treating API documentation with the same rigor as UI ensures a smooth developer experience.
**Action:** Always verify @extend_schema decorators against the actual Serializer fields and implementation logic (e.g., timezone/format) to prevent confusing the API consumers.
