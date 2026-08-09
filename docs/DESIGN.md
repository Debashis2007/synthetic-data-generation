# Design: Synthetic Data Generation

**Project:** `synthetic-data-generation`  
**Parent system design:** `08-finetuning-eval-data-pipelines.md`

## 1. What this POC demonstrates

Teacher-pinned synthetic generation with mix-ratio cap to reduce collapse risk.

## 2. Architecture (POC)

```text
POST /synthesize → MockLLM(teacher pin) → enforce ratio ≤ 0.5
```

## 3. Patterns used (and why)

| Pattern | Why used | Where in code |
|---------|----------|---------------|
| Teacher revision pin | `latest` teacher makes lineage impossible. | `TEACHER` constant. |
| Synthetic ratio cap | 100% synth FT collapses diversity. | HTTP 400 if >0.5. |
| Manifest fields | Training must record teacher + ratio. | Response metadata. |

## 4. Key endpoints

`GET /health`, `POST /synthesize`

## 5. Tradeoffs / POC limits

No diversity entropy metrics computed.

## 6. How to run

See the **Run (self-contained POC)** section in [`../README.md`](../README.md).

This folder is self-contained and can be published as its own GitHub repository.

## 7. Design walkthrough video

Narrated with **ElevenLabs Debpro voice** and Debpro still image (via [GitaProject](/Users/deb/Development/GenAI/GitaProject)):

- Video: [`video/design-overview.mp4`](./video/design-overview.mp4)
- Script: [`video/narration.txt`](./video/narration.txt)

