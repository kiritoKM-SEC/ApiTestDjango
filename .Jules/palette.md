## 2025-05-22 - Actionable API Error Messages
**Learning:** API error messages should not only state what went wrong (e.g., "User already exists") but also provide a clear next step for the user (e.g., "Please choose a different username"). This reduces friction in the registration process.
**Action:** Always check if error messages can be improved with guidance on how to resolve the issue.

## 2025-05-22 - API Documentation Accuracy
**Learning:** For developers, the API documentation (e.g., OpenAPI/Swagger) is the primary user interface. Discrepancies between documentation (like `M:H` vs `H:M` format) and actual behavior create a poor "Developer Experience" (DX).
**Action:** Verify that `@extend_schema` or equivalent documentation decorators exactly match the implementation logic and expected data types.
