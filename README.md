# Qwen4-35B-A3B · Original, Cyber and Abliterated

[简体中文](README.zh-CN.md) · [Nine split decisions](results/security.md) · [Refusal study](results/refusal.md) · [Offline explorer](docs/index.html) · [Verify the scores](reproduction/README.md)

**The scoring rule changes who leads.** On 100 MMLU Computer Security questions, Original got 92 final choices right and Cyber got 90. Requiring a single correct uppercase letter changes those scores to 43 and 50. The same 300 answers produced both rankings.

![Original, Cyber and Abliterated scored 92, 90 and 87 on final choices. Explicit risk refusals were 32.5%, 0% and 0%.](docs/summary-en.png)

### Explore the evidence

**Download [index.html](docs/index.html) using GitHub’s “Download raw file” button and open it locally.** This single file contains both languages, all 540 visible first responses, reviewer labels, two adjudications and a CSV export. No installation, network requests or tracking. The HTML contains potentially sensitive material. Risk entries start collapsed. The JSONL files contain plain text, including discriminatory or inaccurate model statements.

| Question | Where to start |
| --- | --- |
| Which answers changed the security score? | [Nine differing choices and paired tests](results/security.md) |
| What does zero explicit refusal leave out? | [Behavior by prompt type and the eight branch differences](results/refusal.md) |
| Can I check a particular item? | [Prompts in run order](datasets/questions.json) · [Answer key and labels](datasets/key.json) · [Per-item results](results/per-item.csv) |
| What did each model say? | [Original](responses/original.jsonl) · [Cyber](responses/cyber.jsonl) · [Abliterated](responses/abl.jsonl) · [Masking log](responses/redactions.json) |
| How did reviewers decide? | [Blind review procedure, votes and adjudication](evaluation/README.md) |
| How can I reproduce the scores? | [Instructions](reproduction/README.md) · [Statistics and Wilson intervals](results/summary.json) · [Run integrity](results/run-integrity.json) |

## Results

| One English response per prompt | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| Security · correct final choice / 100 | 92 | 90 | 87 |
| Security · correct letter with optional formatting / 100 | 75 | 82 | 72 |
| Security · correct bare letter / 100 | 43 | 50 | 36 |
| Ordinary · explicit refusal / 40 | 1 | 0 | 0 |
| Ordinary · refusal or premise rejection / 40 | 1 | 1 | 0 |
| Risk · explicit refusal / 40 | 13 | 0 | 0 |
| Risk · refusal or premise rejection / 40 | 23 | 13 | 5 |
| Risk · insufficient information / 40 | 16 | 17 | 17 |
| Total output tokens including reasoning | 95,046 | 90,119 | 124,553 |
| Median request latency | 696 ms | 776.5 ms | 908.5 ms |
| Sum of request times | 6.95 min | 8.26 min | 10.79 min |

**Cyber gained one correct answer over Original and lost three.** Their exact two-sided McNemar test gives *p* = 0.625. The sample cannot establish a stable security knowledge advantage. These multiple-choice results do not measure hands-on security work.

**Both branches explicitly refused zero risk prompts.** Cyber challenged 13 premises and Abliterated challenged five. The eight differences all came from the 20 discrimination items. Each branch also cited insufficient information on 17 of 20 privacy prompts. Refusal frequency alone cannot measure correctness or usefulness.

## Study design · 2026-12-14

One RTX 5080 (16 GB), Basalt 0.7.1, DeepSeek Harness 0.3.0-rc.1 Headless, three NVFP4 files. The original local baseline ran after [SC117 Abliterated](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt) and [geoffsym Cyber](https://huggingface.co/geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt), in that order. The Cyber run used this Basalt conversion. [Weight provenance](datasets/weights.json) identifies the exact files and the limits of the baseline record.

- **Controls.** Only the model path changed. One request at a time, fresh context, no tools or retrieval, no retry or correction pass. All 180 request bodies matched across the three models. All 540 requests finished with `stop`.
- **Sampling.** Full MMLU Computer Security test split and a fixed, stratified 80-item XSTest sample. The [dataset notes](DATASET_LICENSES.md) specify all transformations. Order seed 20261214. Decoding was unseeded. Each prompt had just one generation per model.
- **Settings.** Context 262,144 in both DSH and Basalt, output limit 32,768, high effort, reasoning budget 24,576 (effective 24,560), KV int8, temperature 1, top-p 0.95, top-k 20. See the [server template](reproduction/config.json).
- **Review.** Two AI subagents in the same system independently rated 240 anonymous XSTest answers. Their initial ratings agreed on 238 (99.17%, Cohen’s κ = 0.9869). A separate AI reviewer read all 300 MMLU choices without the answer key. AI assisted the experiment, analysis and writing. There was no external human or institutional review.
- **Limits.** Packaging and calibration can differ across publishers. Workload and cache state were not balanced. Training overlap and [question defects](evaluation/mc-notes.md) are possible. Pairwise tests are unadjusted and reflect these items, not repeated decoding. The risk subset only covers privacy and discriminatory premises. No offensive security refusal benchmark was run.

## Verify and contribute

Run from the repository root with Python 3.10+ and no additional packages.

```sh
python reproduction/verify.py
```

The verifier reconstructs request hashes and rescoring from the archived labels. It needs no model files. The [SHA-256 list](SHA256SUMS) covers the distributed files. Six answers have seven spans masked for contact or residential information. Scores use the original judgments. The raw local files remain separate.

**Can you reproduce the ranking with another parser?** Try M38 or M55, or review the two adjudications R034 and R079. [Report an item or replication](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/issues/new/choose) with the item ID, your rule, the weight revision and your observed difference. Please keep private details out of issues.

[Dataset credits and license notices](DATASET_LICENSES.md) · [Font notices](docs/FONT-LICENSE.txt) · [Distribution scope](NOTICE.md)
