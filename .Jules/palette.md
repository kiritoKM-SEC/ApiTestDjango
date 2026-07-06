## 2025-05-14 - Aligning API Documentation with Serializers
**Learning:** API response examples in OpenAPI schemas often drift from actual serializer implementations, leading to poor Developer Experience (DX). In this project, `UserSerializer` only included `username` and `is_active`, but the documentation examples included `id` and `email`.
**Action:** Always verify the actual fields in the referenced serializer when defining `OpenApiExample` values to ensure documentation accuracy.
