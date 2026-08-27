# Constraints

- The assistant must never be the sole basis for a safety-relevant maintenance decision;
  a qualified technician must confirm any suggested action against the physical
  equipment before acting, especially on machinery requiring lockout-tagout or
  comparable isolation procedures.
- Equipment manuals are vendor-owned, copyrighted material with usage restrictions;
  learners must verify each vendor's licence terms before indexing a manual or sending
  its content to a third-party model provider.
- Plant-floor network connectivity is inconsistent, particularly at the oldest plant, and
  cannot be assumed reliable enough for a tool that requires constant real-time access.
- Sensor and alarm data sits on a separate operational technology (OT) network from the
  office IT network; any integration must respect existing network segmentation and
  cannot connect a general-purpose AI service directly to the OT network.
- The existing CMMS is limited and cannot be replaced during the pilot; any tool must
  work alongside it and cannot assume clean or complete historical work-order data.
- Budget for the pilot is tied to a downtime-reduction business case; finance will not
  accept assumed technician time savings as the basis for approval without measured
  evidence.
- The pilot timeline is tied to a planned maintenance shutdown window; the team needs
  credible evidence before that window to justify wider use during it, and cannot assume
  an extended timeline if the window is missed.
- Technician notes are informally written and were never intended for performance
  evaluation; using them to score or rank technicians without agreement would undermine
  trust and adoption.
- IT support for plant systems is limited and shared across all three plants, and cannot
  maintain complex custom integrations beyond the pilot.
- No one has yet agreed who owns ongoing curation of manual content, alarm-threshold
  changes or model updates after the pilot ends.
