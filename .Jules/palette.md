## 2025-05-14 - Aligning OpenAPI Examples with Serializers
**Learning:** Inconsistent OpenAPI examples (e.g. including fields not present in the Serializer or using invalid Python types like set literals) create significant friction for developers consuming the API. Developer Experience (DX) is a critical component of the overall application quality in API-first projects.
**Action:** Always cross-reference `OpenApiExample` values with the `fields` definition in the associated `ModelSerializer` and ensure response examples use dictionaries to maintain schema integrity.
