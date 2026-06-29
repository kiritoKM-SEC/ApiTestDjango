## 2025-05-15 - [API Documentation as UX]
**Learning:** In headless or API-first applications, the OpenAPI documentation is the primary user interface for developers. Mismatches between implementation and documentation (e.g., incorrect response schemas or time formats) are equivalent to broken UI elements.
**Action:** Always verify that `@extend_schema` examples match the actual output of the serializer or view. Use dictionary literals for response examples instead of set literals to ensure compatibility with DRF-spectacular.
