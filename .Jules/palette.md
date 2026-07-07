## 2026-07-07 - [API Error Clarity]
**Learning:** Typos in user-facing error messages (e.g., "exsists") reduce trust and professionalism in the interface.
**Action:** Always double-check spelling in error responses and verify them with automated tests.

## 2026-07-07 - [API Documentation Alignment]
**Learning:** Mismatches between API documentation (OpenAPI) and actual serializer implementations cause friction for developers and potential bugs in clients.
**Action:** Ensure @extend_schema examples exactly match the fields and formats returned by the underlying serializers and logic.
