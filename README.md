# Use Case: Synthetic Data Generation

**Author fingerprint:** `DBHATT-Debashis2007-SystemDesignPOC-2026` — Debashis Bhattacharjee ([@Debashis2007](https://github.com/Debashis2007))

**YouTube walkthrough:** [Synthetic Data Generation — System Design #Shorts](https://youtu.be/QtrOAL-p-bo)

**Design doc:** [docs/DESIGN.md](./docs/DESIGN.md) — architecture, patterns, and why.


**Parent system design:** [08 — Fine-Tuning / Eval Data Pipelines](https://github.com/Debashis2007/synthetic-data-generation/blob/main/08-finetuning-eval-data-pipelines.md)

## Users & problem

Teams scale limited human data with teacher models. Without pins and mix ratios, synthetic data causes echo chambers and model collapse.

## Requirements & SLOs

| Requirement | Target |
|-------------|--------|
| Teacher pin | Exact teacher revision in manifest |
| Mix ratio | Cap synthetic fraction |
| Diversity | Measure topic/style entropy |
| Filter | Quality + safety quarantine |

## Design (from parent)

```
Seed prompts → teacher generate → validate/filter
  → dedupe vs human + eval firewall
  → blessed synthetic@version
  → mix with human per recipe
```

## Specializations

| Concern | Synthetic choice |
|---------|------------------|
| Recipes | Documented blend percentages |
| Iteration | Don’t train teacher on its own unchecked outputs recursively |
| Cost | Batch inference pool, not interactive fleet |
| Audit | Trace each record to teacher + seed |

## Failure modes

- Unpinned teacher “latest” → forbid; require digest.
- 100% synthetic FT → enforce mix policy.
- Safety-violating synth → same quarantine path as human data.




## Design walkthrough (opens on GitHub)

> **Watch on YouTube:** [Synthetic Data Generation — System Design #Shorts](https://youtu.be/QtrOAL-p-bo)


![Design overview](docs/video/design-overview.gif)

Full narrated video (download): [docs/video/design-overview.mp4](docs/video/design-overview.mp4)

## Run (self-contained POC)

This folder is a **standalone** project (safe to split into its own GitHub repo).

```bash
cd synthetic-data-generation
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
PYTHONPATH=. python -m uvicorn app.main:app --reload --port 8000
```

```bash
curl -s http://127.0.0.1:8000/health | jq
```

curl -s -X POST http://127.0.0.1:8000/synthesize -H 'Content-Type: application/json' -d '{"seed":"explain photosynthesis","synthetic_ratio":0.3}' | jq

---

**Copyright (c) 2026 Debashis Bhattacharjee. All Rights Reserved.**  
Unauthorized copying or redistribution of this material is prohibited.  
GitHub: [Debashis2007](https://github.com/Debashis2007)

