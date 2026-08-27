# ADR: Vendor-licensed retrieval for maintenance triage support

## Status

Accepted for pilot

## Context

Kestrel wants technicians to retrieve relevant manual sections and past fixes faster
during triage. Equipment manuals are vendor-owned and copyrighted with usage
restrictions, sensor and alarm data sits on a separate OT network from the office IT
network, and the existing CMMS cannot be replaced during the pilot.

## Decision

The pilot will index only manuals for equipment where a signed vendor licence permits
indexing and third-party model use, and a curated set of CMMS work-order notes from one
plant. Sensor and alarm data will be read from the historian through an existing
IT-side export rather than a direct connection into the OT network. Retrieval will
enforce equipment-level access and will always return the suggested source (manual
section, prior work order or note) alongside any suggestion, with no automated action on
the CMMS or equipment itself.

## Alternatives considered

1. Index all available manuals regardless of vendor licence terms.
2. Connect the retrieval service directly to the OT network for live alarm data.
3. Use keyword search across the CMMS without a language model.

## Consequences

The pilot covers less equipment and lacks live alarm context, but avoids licence
exposure and OT network risk. The approach requires ongoing manual curation and does not
resolve the underlying gap in written tribal knowledge on its own.

## Validation

Test retrieval against safety-critical and non-safety-critical equipment scenarios to
confirm the tool never returns a suggestion framed as an instruction to skip
lockout-tagout or a comparable isolation step. Include stale-manual and missing-sensor
cases in the evaluation dataset.
