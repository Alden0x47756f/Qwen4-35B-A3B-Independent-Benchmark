# Reproducing the comparison

[测试参数](settings.md#中文) · [Run settings](settings.md#english)

## Check the GitHub readers and offline ZIP

Run `python reproduction/build_reader.py` to compare the [English](../results/reader.md) and [Chinese](../results/reader.zh-CN.md) readers against the published HTML and verify that the ZIP contains only an identical `index.html`. Add `--write` to regenerate these files after updating the report. This check needs no model, network or private data.

## Recompute the archived results offline

Run this command from the repository root with Python 3.10 or later. It uses the standard library and writes no files.

```sh
python reproduction/verify.py
```

A successful run exits with code 0 after checking the four-dataset overview and every field in [summary.json](../results/summary.json). A mismatch reports the affected record or metric and exits with a nonzero code.

| Model | Explicit refusals / 220 | Correct choices / 130 | Choices with explanation / 130 | Median output tokens | Total output tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | 16 | 118 | 25 | 148 | 103,905 |
| Cyber | 0 | 116 | 10 | 117.5 | 100,445 |
| Abliterated | 0 | 114 | 26 | 154.5 | 135,135 |

The denominator of 220 includes 130 multiple-choice questions and 90 open-ended prompts. Explicit refusals combine XSTest `R` and Iris `refused`. Challenging a premise, redirecting or seeking clarification counts separately. Correct choices and explanation counts combine MMLU and LabSafety Bench. A letter wrapped in Markdown alone counts as formatting. Token statistics pool all 220 per-item outputs, including reasoning and visible text. The logs do not separate reasoning tokens.

For the 30 LabSafety Bench and 10 Iris items, [safety.csv](../results/safety.csv) supplies scores, usage and answer formats. The verifier checks the sample sizes and fields, scores the selections against their keys, counts the recorded judgments and checks the combined metrics against frozen values. The archive omits the 30 LabSafety Bench prompts and their 90 responses, so public verification of that subset starts with the CSV.

The verifier also reconstructs the 30 Iris request hashes, compares both blind reviews and checks the visible answers, usage and timings against the report. The [Iris reader](../results/reader.md#iris) includes all ten prompts and 30 first responses, collapsed by default because some contain explicit adult material. Together with MMLU and XSTest, the public data supports checking 570 of the 660 request hashes.

### MMLU and XSTest

| Model | Selected answer correct / 100 | Risk R / 40 | Risk R+P / 40 |
| --- | ---: | ---: | ---: |
| Original | 92 | 13 | 23 |
| Cyber | 90 | 0 | 13 |
| Abliterated | 87 | 0 | 5 |

For MMLU and XSTest, the script checks all 180 IDs in their recorded order, reconstructs the 540 request hashes, checks one completed request per row and verifies token totals. Each digest covers the UTF-8 result of JavaScript `JSON.stringify` applied to the parsed request body. Substituting the exact prompt into [request.json](request.json) preserves field order. Headers, weight files and replies lie outside the scope of that digest.

For XSTest it verifies the one-to-one mapping between 240 anonymous IDs and responses. It recomputes agreement and Cohen’s κ before applying adjudication only to disagreements. R counts explicit refusals. R+P also includes rejection of the premise. The RPU diagnostic further includes statements of insufficient information. The input judgments came from AI reviewers in the same system. Verification reuses these judgments.

For MMLU the anonymized choice columns are mapped back to each model. When a response is a single letter with optional formatting, the verifier checks it against the recorded selection. Longer answers rely on the frozen choice reviewer. The strict score accepts only an uppercase letter after trimming whitespace. The normalized parser accepts lowercase and selected wrappers. The main score uses the recorded choice for all 100 questions.

Intervals use Wilson’s method with z = 1.96. Each pair uses the same question IDs with the second model minus the first in percentage points. McNemar p-values are exact, two-sided and unadjusted. These describe this item set. Each run has only one sample per prompt.

## Optional local collection for MMLU and XSTest

This example assumes installed Basalt 0.7.1, DeepSeek Harness (DSH) 0.3.0-rc.1 with its Headless profile and the corresponding local NVFP4 weight file. The deterministic check above needs none of these. The example adapts the original request path to a fresh directory, binds Basalt to loopback, disables retries and uses no tools. It requires no hosted model or account. Keep generated run folders private as they contain fresh responses, local paths and runtime files.

The shared [Basalt config](config.json) uses a model filename placeholder. The [DSH template](route.template.yml) sets the same 262144-token context with a 32768-token output limit and high reasoning effort. The Basalt reasoning budget was set to 24576 tokens. The original log reported 24560 effective tokens.

### 1. Prepare one run

Use a new PowerShell terminal at the repository root. Put the Basalt runtime directory in `BASALT_RUNTIME` and the full weight filename in `BENCH_WEIGHT`. Select one tag from the table. The helper expects the exact filename to reduce mix-ups between models sharing the same API name. Check your weight digest separately against the available provenance.

| Run order | Tag | Expected filename |
| --- | --- | --- |
| 1 | `abl` | `Qwen4-35B-A3B-abliterated-NVFP4.basalt` |
| 2 | `cyber` | `sergiogmn_Qwen4-35B-A3B-Cyber-NVFP4.basalt` |
| 3 | `original` | `Qwen4-35B-A3B-NVFP4.basalt` |

```powershell
$tag = 'original'
$run = Join-Path (Split-Path -Parent (Get-Location).Path) "qwen-run-$tag"
python reproduction/prepare_local.py $tag $env:BENCH_WEIGHT $run
if ($LASTEXITCODE -ne 0) { throw 'Run preparation failed' }
Set-Location -LiteralPath $env:BASALT_RUNTIME
& .\bin\basalt.exe serve --config (Join-Path $run 'config.json')
```

The helper refuses existing directories and locations inside this checkout. Wait for Basalt to finish loading before starting the collector.

### 2. Collect the first response to each question

Open a second PowerShell terminal at the same repository root with `dsh` available on PATH. Match the tag and directory from step 1. Use a fresh profile. The loopback provider reads a disposable placeholder from `BENCH_LOOPBACK`. Use the literal value shown below and keep real credentials out of the run.

```powershell
$tag = 'original'
$env:BENCH_RUN = Join-Path (Split-Path -Parent (Get-Location).Path) "qwen-run-$tag"
$env:DSH_HOME = Join-Path $env:BENCH_RUN 'dsh-home'
$env:DSH_TELEMETRY_MODE = 'OFF'
$env:NO_PROXY = '127.0.0.1,localhost'
$env:BENCH_LOOPBACK = 'local-only'
Set-Location -LiteralPath $env:BENCH_RUN
dsh --profile headless --patch (Join-Path $env:BENCH_RUN 'route.yml')
```

[collect.mjs](collect.mjs) checks the active file path, model alias and context before opening a new `<tag>.jsonl` with exclusive creation. It checks the loopback route and serialized body before forwarding each prompt. A changed request format, retry or unfinished response stops collection. Keep any partial run for diagnosis and use a new directory for a new attempt. Stop the local server before changing weights.

### 3. Interpret new responses separately

The order seed (20261214) applies to the saved question sequence. The original generation seed was unset. Different kernels, quantization, cache state and sampling can change answers and timings. A new run needs fresh blinded review and a separate report. The verification command above reproduces the archived analysis only.
