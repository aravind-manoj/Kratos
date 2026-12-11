---
name: path_traversal_testing
description: Controlled validation of path normalization and file-boundary enforcement
---

# Path Traversal Testing

Use this skill only for assigned file, download, or path parameters. Prefer a
coordinator-provided canary file or harmless known resource.

## Test Sequence

1. Record normal behavior for an in-scope file or directory identifier.
2. Change one path separator, encoding, or normalization feature at a time.
3. Confirm whether the resolved path escapes the intended directory using only
   a harmless canary. Do not read secrets, credentials, or sensitive system
   files.
4. Check read and write behavior separately; do not create or overwrite files
   outside an explicitly assigned test directory.
5. Report the normalization behavior, evidence, and boundary that could not be
   safely tested.
