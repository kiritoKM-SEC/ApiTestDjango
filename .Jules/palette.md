## 2025-05-15 - [API Documentation as DX-UX]
**Learning:** API documentation is the UI for developers. Mismatches between implementation and documentation (like incorrect time formats or invalid JSON examples) create friction and distrust in the API. Small typos in error messages also reflect poorly on the project's polish.
**Action:** Always verify that `@extend_schema` examples and descriptions match the actual implementation logic and response formats. Use dictionaries instead of set literals in documentation to avoid schema generation errors.
