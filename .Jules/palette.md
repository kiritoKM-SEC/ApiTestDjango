## 2025-05-22 - [Developer Experience as UX]
**Learning:** API documentation (DX) is as critical as UI (UX). Mismatches between `@extend_schema` and actual implementation (like incorrect time formats or malformed response structures) lead to developer frustration.
**Action:** Always verify that `drf-spectacular` generates a clean schema with no warnings and that all examples match the actual logic. Use `inline_serializer` for ad-hoc responses.
