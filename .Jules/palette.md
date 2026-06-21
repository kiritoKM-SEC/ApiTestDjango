## 2025-05-15 - [API Documentation as UX]
**Learning:** In API-first projects, the Developer Experience (DX) is as important as the User Experience (UX). Mismatches between implementation (e.g., time formats) and documentation (e.g., OpenAPI schemas) are "UX bugs" for developers. Correcting typos in error messages and ensuring time format consistency (e.g., UTC) significantly improves trust in the API.
**Action:** Always verify `@extend_schema` examples against actual function return values and use structured `OpenApiResponse` with `OpenApiExample` to provide clear, actionable documentation.
