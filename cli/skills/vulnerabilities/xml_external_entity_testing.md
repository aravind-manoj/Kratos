---
name: xml_external_entity_testing
description: Safe XML parser checks for external entity resolution and unsafe document processing
---

# XML External Entity Testing

Use this skill only for assigned XML inputs or document-processing paths. Keep
probes local and harmless.

## Test Sequence

1. Confirm the endpoint accepts XML and record its normal parser behavior.
2. Use a small document with an internal entity and a harmless marker to test
   whether declarations are processed.
3. Do not reference local secret files, metadata endpoints, internal services,
   or public callback hosts. Test external resolution only against a
   coordinator-provided controlled destination.
4. Avoid entity expansion or payloads designed to consume excessive resources.
5. Report parser evidence and distinguish external resolution from ordinary
   XML parsing errors.
