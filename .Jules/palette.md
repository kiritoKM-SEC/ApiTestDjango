# Palette's Journal

## 2025-05-22 - [Consistency in API Documentation]
**Learning:** Treat API documentation (Developer Experience/DX) with the same rigor as UI (User Experience/UX). Inconsistencies between the implementation (e.g., time format `H:M`) and the documentation (e.g., schema example `M:H`) lead to confusion and bugs for API consumers.
**Action:** Always verify that `@extend_schema` examples and response types precisely match the actual logic in the ViewSet or Serializer.
