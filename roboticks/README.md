# Roboticks instrumentation for the Autoware Universe showcase

This is a fork of [autowarefoundation/autoware.universe](https://github.com/autowarefoundation/autoware.universe)
plus a small V&V layer that demonstrates how the Roboticks platform
instruments an open-source L4 ADS stack end-to-end.

The Roboticks layer is intentionally **additive**:
- nothing in upstream Autoware was modified;
- everything new lives under `roboticks/` and `.github/workflows/roboticks.yml`.

If you forked this repo and want to instrument your own Autoware-derived
fork, the only steps are:

1. Install the Roboticks GitHub App on your fork (via the Roboticks UI).
2. Set `ROBOTICKS_API_KEY` and `GH_PAT` (until the SDK is on PyPI) as
   Actions secrets.
3. Adjust `roboticks/requirements/*.yaml` and
   `roboticks/STANDARDS_CROSSWALK.md` for your scope.

## Layout

```
roboticks/
├── README.md                # This file.
├── STANDARDS_CROSSWALK.md   # REQ ↔ ISO 26262 / SOTIF / ISO 25010 mapping.
├── requirements/
│   ├── safety.yaml          # ASIL-anchored safety requirements.
│   └── functional.yaml      # Latency / availability / replanning REQs.
└── tests/
    └── unit/
        └── test_safety_invariants.py  # @confirms-tagged pytest cases.
```

The Roboticks workflow [`/.github/workflows/roboticks.yml`](.github/workflows/roboticks.yml)
runs the test suite on every push to `main` and every PR, then ingests
the resulting JUnit XML into the Roboticks platform via `rbtk ingest
upload`. Coverage shows up live on the
`autoware-showcase` project's Traceability Matrix.

## Why this exists

Autoware Universe is the de-facto open-source reference for an L4 ADS
stack. The V&V evidence problem there is real:
- many teams maintain their own forks (Tier IV, Apex AI, eVTOL groups,
  research labs) but each carries the same compliance debt;
- ISO 26262 / SOTIF / UN R157 auditors want a **chain** of evidence
  from a published requirement clause to a passing test, not a wiki
  page that says "we test perception";
- the certified toolchain (Cantata, VectorCAST, …) ingests evidence,
  not raw test logs — and that's the gap Roboticks fills.

We are **not** the certifying oracle. The platform produces audit-ready
evidence packs (PDF + ReqIF + tamper-evident chain); the certified
toolchain reads them.

## Reproducing locally

```bash
pip install pytest
pip install "git+https://x-access-token:$GH_PAT@github.com/Roboticks-IO/roboticks-sdk.git@main"

pytest roboticks/tests/unit --junitxml=/tmp/results.xml
xmllint --xpath '//property[starts-with(@name, "roboticks.")]' /tmp/results.xml
```

You should see one `<property name="roboticks.confirms" value="REQ-AW-…"/>`
per test case — that's the wire-contract handshake the platform reads.
