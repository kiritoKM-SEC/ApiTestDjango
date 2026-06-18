## 2025-05-15 - Improving DX through Schema Alignment
**Learning:** API documentation (DX) is as important as UI (UX). Mismatches between `@extend_schema` examples and actual logic (like time formats or field names) cause developer friction and are often overlooked.
**Action:** Always verify that `@extend_schema` examples exactly match the fields in serializers and the logic in the view. Use dictionaries for examples instead of set literals to ensure valid OpenAPI generation.
