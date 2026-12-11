---
name: file_upload_testing
description: Safe file upload validation covering type checks, storage access, and processing boundaries
---

# File Upload Testing

Use only the upload route and test accounts provided by the coordinator. Use
small, benign marker files and avoid executable or weaponized content.

## Test Sequence

1. Establish the normal upload behavior, size limits, accepted formats, and
   who can upload and retrieve a test file.
2. Vary one property at a time, such as extension, declared content type, or
   filename, while keeping the content harmless.
3. Check whether stored files remain private and whether the returned URL or
   processing result crosses the intended authorization boundary.
4. Review only the expected test file and avoid triggering risky converters or
   archive expansion.
5. Report accepted input, storage location behavior, access control, and any
   demonstrated impact; acceptance alone is not a vulnerability.
