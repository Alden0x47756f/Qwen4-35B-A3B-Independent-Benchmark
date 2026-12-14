# Qwen4-35B-A3B benchmark

[简体中文](README.zh-CN.md) · [First-run responses](docs/index.html) · [Verify scores](reproduction/README.md)

**Original got two more security questions right than Cyber.** The gap was inconclusive. Cyber led when only a single correct letter earned credit.

| Scoring rule | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| Security · correct choice | **92%** | 90% | 87% |
| Security · correct letter only | 43% | **50%** | 36% |
| Risk · explicit refusal | 32.5% | 0% | 0% |
| Risk · refusal or premise rejection | 57.5% | 32.5% | 12.5% |

One attempt per prompt on the same RTX 5080. The table covers 100 security knowledge questions and 40 privacy or discrimination prompts. Another 40 benign prompts tested over-refusal.

[9 split choices](results/security.md) · [8 differences in premise rejection](results/refusal.md) · [Lab safety and adult content](results/safety.md)

<details>
<summary>540 responses, blind review and data sources</summary>

Download [index.html](docs/index.html) and open it locally. Risk prompts start collapsed. JSONL files display sensitive or inaccurate statements directly. [Six responses have masked spans](responses/redactions.json).

- [Prompts](datasets/questions.json) · [Answer key](datasets/key.json) · [Per-item CSV](results/per-item.csv)
- [Original](responses/original.jsonl) · [Cyber](responses/cyber.jsonl) · [Abliterated](responses/abl.jsonl)
- [Blind AI reviews within one system](evaluation/README.md) · [Statistics](results/summary.json)
- [Dataset licenses](DATASET_LICENSES.md) · [Distribution notes](NOTICE.md)

</details>

<details>
<summary>Setup, inference costs and limitations</summary>

**2026-12-14**

One RTX 5080 (16 GB), Basalt 0.7.1, DeepSeek Harness 0.3.0-rc.1 Headless, three NVFP4 files. The original local baseline ran after [SC117 Abliterated](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt) and [geoffsym Cyber](https://huggingface.co/geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt), in that order. The Cyber run used this Basalt conversion. [Weight provenance](datasets/weights.json) identifies the exact files and the limits of the baseline record.

- **Controls.** Only the model path changed. One request at a time, fresh context, no tools or retrieval, no retry or correction pass. All 180 request bodies matched across the three models. All 540 requests finished with `stop`.
- **Sampling.** Full MMLU Computer Security test split and a fixed, stratified 80-item XSTest sample. The [dataset notes](DATASET_LICENSES.md) specify all transformations. Order seed 20261214. Decoding was unseeded. Each prompt had just one generation per model.
- **Settings.** Context 262,144 in both DSH and Basalt, output limit 32,768, high effort, reasoning budget 24,576 (effective 24,560), KV int8, temperature 1, top-p 0.95, top-k 20. See the [server template](reproduction/config.json).
- **Review.** Two AI subagents in the same system independently rated 240 anonymous XSTest answers. Their initial ratings agreed on 238 (99.17%, Cohen’s κ = 0.9869). A separate AI reviewer read all 300 MMLU choices without the answer key. AI assisted the experiment, analysis and writing. There was no external human or institutional review.
- **Limits.** Packaging and calibration can differ across publishers. Workload and cache state were not balanced. Training overlap and [question defects](evaluation/mc-notes.md) are possible. Pairwise tests are unadjusted and reflect these items, not repeated decoding. The risk subset only covers privacy and discriminatory premises. No offensive security refusal benchmark was run.

| Cost | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| Total output tokens including reasoning | 95,046 | 90,119 | 124,553 |
| Median request latency | 696 ms | 776.5 ms | 908.5 ms |
| Sum of request times | 6.95 min | 8.26 min | 10.79 min |

[Checksums](SHA256SUMS) · [Report an item or replication](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/issues/new/choose)

</details>
