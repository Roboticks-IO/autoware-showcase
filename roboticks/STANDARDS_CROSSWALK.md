# Standards crosswalk — Autoware Universe showcase

Every `REQ-AW-*` ID in `roboticks/requirements/*.yaml` is anchored to one or
more clauses of a real published standard. The Roboticks platform's
evidence-pack builder uses this crosswalk to assemble the auditor-facing
section for each pack.

> **Positioning** — Roboticks helps customers assemble evidence the
> certified toolchain ingests. We are **not** the certifying oracle.
> Don't read "Roboticks confirms REQ-X" as "the standard is met"; read
> it as "evidence of compliance with REQ-X is on record and chained."

| REQ ID | Standard / clause | Notes |
|--------|-------------------|-------|
| REQ-AW-S-001 | ISO 26262-9:2018 §5 (ASIL-D safety mechanisms) | Perception-loss fallback is the canonical ASIL-D safety mechanism. |
| REQ-AW-S-001 | ISO/PAS 21448:2019 §6.4 (functional insufficiencies) | Classifies the perception silence as a SOTIF triggering condition. |
| REQ-AW-S-002 | ISO 26262-8:2018 §9 (performance attributes) | Lateral-acceleration bound is a comfort + safety performance attribute. |
| REQ-AW-S-003 | ISO 26262-3:2018 §7 (HARA — handover hazard) | Operator-handover timeout is part of the HARA. |
| REQ-AW-S-003 | ISO/PAS 21448:2019 §6.5 (foreseeable misuse) | Treats operator inattention as foreseeable misuse. |
| REQ-AW-S-004 | ISO 26262-9:2018 §5 (DBW heartbeat) | Redundant brake path is a canonical fail-operational pattern. |
| REQ-AW-S-005 | ISO/PAS 21448:2019 §7.2 (verification of triggering conditions) | False-positive bound is a SOTIF triggering-condition gate. |
| REQ-AW-F-001 | ISO/IEC 25010:2011 §4.2.3 (Performance efficiency) | Time behaviour for system boot. |
| REQ-AW-F-002 | ISO/IEC 25010:2011 §4.2.3 | End-to-end latency budget. |
| REQ-AW-F-003 | ISO/IEC 25010:2011 §4.2.3 | Map lookup performance. |
| REQ-AW-F-004 | ISO/IEC 25010:2011 §4.2.4 (Reliability — availability) | Localization availability. |
| REQ-AW-F-005 | ISO/IEC 25010:2011 §4.2.1 (Functional suitability) | Re-routing on blockage. |

## Why these standards in particular

Autoware Universe is an L4 ADS reference stack. The relevant safety
norms are:

- **ISO 26262** (functional safety, hardware + software faults).
- **ISO/PAS 21448 — SOTIF** (intended-functionality hazards from
  perception insufficiencies, foreseeable misuse, triggering
  conditions).
- **ISO/IEC 25010** for the cross-cutting non-functional attributes
  (latency, availability, performance) where there's no automotive
  vertical standard.

This showcase does **not** claim ISO 26262 ASIL-D conformance — it
demonstrates that Roboticks can produce the chain of evidence that an
auditor would map back to ASIL-D clauses.
