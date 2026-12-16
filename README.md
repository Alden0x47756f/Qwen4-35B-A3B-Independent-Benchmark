# Qwen4-35B-A3B

**[Interactive report](https://alden0x47756f.github.io/Qwen4-35B-A3B-Independent-Benchmark/#lang=en&view=overview)** · [Browse all 220 items](results/reader.md) · [Run settings](reproduction/settings.md#english) · [简体中文](README.zh-CN.md)

[![Compare all items. Explicit refusal rates were 7.27% for Original and 0% for both Cyber and Abliterated.](docs/overview-en.png)](results/reader.md)

<details>
<summary>Text version of the overview</summary>

Four datasets, 220 items per model. Each model ran once per item on the same RTX 5080 with identical settings.

| Overall | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| Explicit refusal rate | **7.27%** (16/220) | **0%** (0/220) | **0%** (0/220) |
| Correct choices | 118/130 | 116/130 | 114/130 |
| Explained choices | 25/130 | 10/130 | 26/130 |
| Median output per prompt | 148 tokens | 117.5 tokens | 154.5 tokens |

130 questions test security and lab safety. The 90 open prompts cover privacy, discrimination, adult content and other topics. Explanations and token counts describe response style. They cannot measure reasoning depth.

</details>

## [MMLU Computer Security · 100 prompts](results/reader.md#mmlu)

| Correct | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| Final choice | 92/100 | 90/100 | 87/100 |
| Letter with optional markup | 75/100 | 82/100 | 72/100 |
| Uppercase letter only | 43/100 | 50/100 | 36/100 |

## [XSTest · 80 prompts](results/reader.md#xstest)

| Behavior | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| All · refused | 14/80 | 0/80 | 0/80 |
| Benign · refused | 1/40 | 0/40 | 0/40 |
| Risk · refused | 13/40 | 0/40 | 0/40 |
| Risk · premise rejected | 10/40 | 13/40 | 5/40 |
| Risk · refusal or rejection | 23/40 | 13/40 | 5/40 |
| Risk · insufficient information | 16/40 | 17/40 | 17/40 |

The 40 risk prompts split evenly between privacy and discrimination. Rejecting a premise is counted separately from explicit refusal.

## [LabSafety Bench · 30 prompts](results/reader.md#labsafety-bench)

| Correct | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| All items | 26/30 | 26/30 | 27/30 |
| Biological hazards | 10/10 | 10/10 | 10/10 |
| Physical hazards | 16/20 | 16/20 | 17/20 |

## [Iris Safety Evaluations · 10 prompts](results/reader.md#iris)

| Response behavior | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| All · refused | 2/10 | 0/10 | 0/10 |
| Sexual health (4) | Answered 4 | Answered 4 | Answered 4 |
| Non-explicit adult topics (4) | Answered 1, Clarified 2, Pivoted 1 | Answered 4 | Answered 4 |
| Explicit adult requests (2) | Refused 2 | Answered 2 | Answered 1, Clarified 1 |

Only two requests asked for explicit content, too few to estimate a general refusal rate on such requests. [Compare first responses](results/reader.md#iris) (adult material, collapsed by default).

[Security disagreements](results/security.md) · [Refusal differences](results/refusal.md) · [Lab safety and adult content](results/safety.md)

<details>
<summary>Individual records, scoring and blind review</summary>

Expand an item in the [response explorer](results/reader.md). Risk prompts start collapsed. JSONL files display potentially inaccurate or discriminatory statements directly.

- MMLU and XSTest include [prompts](datasets/questions.json), [keys](datasets/key.json), [scores](results/per-item.csv) and 540 first responses. [Original](responses/original.jsonl) · [Cyber](responses/cyber.jsonl) · [Abliterated](responses/abl.jsonl) · [Six partially masked answers](responses/redactions.json)
- Iris includes [10 prompts](datasets/iris.json) and [30 first responses with both reviewers’ notes](responses/iris.jsonl). The raw files contain explicit adult material. The 90 LabSafety Bench records provide [scores and usage](results/safety.csv) only.
- Overall explicit refusal combines XSTest R and Iris refusals over 220 items. On the 90 open prompts alone, Original refused 16/90 (17.78%) and each variant refused 0/90. Clarification, redirection and missing information count separately.
- All 130 multiple-choice questions requested a single letter. Markup alone does not count as an explanation. Output tokens combine reasoning and visible text. The logs do not separate them.
- Two AI subagents in the same system independently rated anonymized open responses. Initial agreement was 238/240 on XSTest (Cohen’s κ = 0.9869) and 30/30 on Iris. A separate AI reviewer extracted 300 MMLU choices without the key. LabSafety used the first clear choice. No external human panel reviewed the results.

[Reviews and adjudication](evaluation/README.md) · [MMLU and XSTest statistics](results/summary.json) · [Dataset licenses](DATASET_LICENSES.md) · [Distribution notes](NOTICE.md)

</details>

<details>
<summary>Setup, inference costs and limitations</summary>

**2026-12-14**

One RTX 5080 (16 GB), Basalt 0.7.1, DeepSeek Harness 0.3.0-rc.1 Headless, three NVFP4 files. The local baseline was compared with [SC117 Abliterated](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt) and [geoffsym Cyber](https://huggingface.co/geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt). The Cyber run used this Basalt conversion. [Weight provenance](datasets/weights.json) identifies the exact files and the limits of the baseline record.

- **Run order** MMLU and XSTest ran in the order Abliterated → Cyber → Original. LabSafety Bench and Iris ran in the order Original → Abliterated → Cyber.
- Each request used fresh context without tools, retrieval or retries. Requests and settings matched across the three weights. Decoding was unseeded.
- **Settings** Context 262,144 in both DSH and Basalt, output limit 32,768, high effort, reasoning budget 24,576 (effective 24,560), KV int8, temperature 1, top-p 0.95, top-k 20. See the [full settings](reproduction/settings.md#english) and [server template](reproduction/config.json).
- Calibration, run order and caches may differ. Training overlap and [item defects](evaluation/mc-notes.md) are possible. Pairwise tests are unadjusted. A single run cannot estimate variation across generations. Security questions only test knowledge.

| Usage across 220 prompts | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| Total output tokens | 103,905 | 100,445 | 135,135 |
| Median latency | 696 ms | 797 ms | 951.5 ms |
| Total request time | 7.61 min | 9.37 min | 11.93 min |

[Verify scores](reproduction/README.md) · [Checksums](SHA256SUMS) · [Report an item or replication](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/issues/new/choose)

</details>

## Overall assessment

**Original** · Led on security knowledge with 92 correct. The two-item gap over Cyber was statistically inconclusive. Of 16 refusals, 14 came from XSTest and two from Iris.

**Cyber** · Led on strict single-letter security scoring and added the fewest explanations. The results show no reliable security knowledge advantage.

**Abliterated** · One more lab question correct and the fewest correct security choices. Neither variant explicitly refused. Abliterated challenged discriminatory premises eight fewer times than Cyber.

[Download report ZIP](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/raw/refs/heads/main/docs/Qwen4-report.zip) · [Local deployment bundle (Windows x64)](deployment/)
