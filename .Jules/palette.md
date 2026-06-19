## 2025-06-19 - [API Schema and Error Message Polish]
**Learning:** In Django REST Framework with drf-spectacular, developers often overlook the `@extend_schema` documentation, leading to mismatches between the documented and actual API behavior. Micro-typos in error messages (like 'exsists') directly impact the developer experience and perceived quality of the API.
**Action:** Always verify that `@extend_schema` examples use correct Python types (dictionaries instead of sets) and that response fields in examples match the actual serializer fields.
