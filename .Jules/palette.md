## 2025-05-15 - Documentation and Implementation Parity
**Learning:** Discrepancies between @extend_schema documentation and actual view implementation (e.g., using set literals instead of dictionaries in response definitions) are common DX bugs that degrade the developer experience.
**Action:** Always verify that @extend_schema response schemas exactly match the dictionary structure and data formats (like 'H:M' time strings) returned by the view implementation.
