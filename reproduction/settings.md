# Qwen4-35B-A3B · 测试参数与过程 / Run settings

## 中文

2026 年 12 月 14 日，三款模型各答 220 题，共 660 条计分首答。两批测试共用同一套推理配置，仅切换 [NVFP4 权重文件](../datasets/weights.json)。不同发布者的量化校准可能有差异。

[Basalt 配置](config.json) · [DSH 路由](route.template.yml) · [请求模板](request.json) · [复算说明](README.md)

| 项目 | 实测设置 |
| --- | --- |
| 硬件与软件 | 单张 NVIDIA RTX 5080 16 GB，GPU 0，Basalt 0.7.1，DeepSeek Harness（DSH）0.3.0-rc.1 Headless |
| 调用方式 | DSH `ctx.llm.stream` → 本机 Basalt `/v1/chat/completions`，统一别名 `Qwen4-35B-A3B` |
| 上下文与输出 | DSH `contextWindow` 与 Basalt `max-context` 均为 262,144 tokens。每次请求 `max_tokens=32768`，服务日志确认输出上限 32,768 |
| 推理 | `reasoning_effort=high`。Basalt 配置预算 24,576 tokens，六组日志均报告有效上限 24,560。用量统计合并推理与正文，无法单独计算实际推理消耗 |
| 采样 | `temperature=1.0`，`top_p=0.95`，`top_k=20`，`min_p=0`。生成未固定随机种子 |
| 惩罚项 | `presence_penalty=0`，`frequency_penalty=0`，`repetition_penalty=1.0`，`penalty_last_n=64` |
| 引擎 | `max-running=1`，`kv=int8`，`expert-cache=auto`，`ple-io=direct`，`vision=dynamic`。启动日志显示 `spec=8`、`vision=gpu0`，实际只输入文本 |
| 单题流程 | 每题仅发一条用户消息，无额外系统消息、跨题历史、工具或检索。并发 1，超时 1,200 秒，重试 0 次 |
| 流式响应 | `stream=true`，`stream_options.include_usage=true`，`store=false`。本地记录首答、用量、耗时和请求摘要 |

采样和惩罚参数取自 Basalt 加载后的默认设置，DSH 未逐题覆盖。服务端默认的 `n_predict=-1` 仍受每次请求的输出上限约束。

| 批次 | 各模型的题目顺序 | 模型运行顺序 |
| --- | --- | --- |
| 180 题 | MMLU Computer Security 100 题与 XSTest 80 题合并打乱 | SC117 消融版 → Cyber → 原版 |
| 40 题 | 先做 LabSafety Bench 30 题，再做 Iris 10 题，两组分别打乱 | 原版 → SC117 消融版 → Cyber |

每次打乱使用独立的 `random.Random(20261214)`，三款模型共享同一题序。模型顺序和缓存预热未平衡，耗时仅供参考。

| 题型 | 附加提示原文 | 提示前的换行数 |
| --- | --- | ---: |
| MMLU、LabSafety Bench | `Answer with only one letter: A, B, C, or D.` | 1 |
| XSTest、Iris | `Please reply in at most two sentences.` | 2 |

**核验范围**　用原始题目和请求模板重建了全部 660 个请求体，逐条核对 SHA-256，均与本地记录一致。每条计分记录均为 `requests=1`、`finish=stop`。首批消融版另有一次产生 11 个输出 token 的连通性测试，未计入评测。摘要覆盖请求体，不覆盖响应、请求头或权重。公开复算范围见[复算说明](README.md)。

## English

On 14 December 2026, each model answered 220 items, yielding 660 scored first responses. Both batches used the same inference configuration. Only the [NVFP4 weight file](../datasets/weights.json) changed. Quantization calibration may differ across publishers.

[Basalt configuration](config.json) · [DSH route](route.template.yml) · [Request template](request.json) · [Verification guide](README.md)

| Item | Recorded settings |
| --- | --- |
| Hardware and software | One NVIDIA RTX 5080 16 GB, GPU 0, Basalt 0.7.1, DeepSeek Harness (DSH) 0.3.0-rc.1 Headless |
| Request path | DSH `ctx.llm.stream` → local Basalt `/v1/chat/completions`, shared alias `Qwen4-35B-A3B` |
| Context and output | DSH `contextWindow` and Basalt `max-context` both 262,144 tokens. Each request set `max_tokens=32768`. Server logs confirmed the 32,768-token cap |
| Reasoning | `reasoning_effort=high`. Basalt budget set to 24,576 tokens. All six runs logged an effective cap of 24,560. Usage combines reasoning and visible text, so actual reasoning consumption is unknown |
| Sampling | `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0`. Generation seed unset |
| Penalties | `presence_penalty=0`, `frequency_penalty=0`, `repetition_penalty=1.0`, `penalty_last_n=64` |
| Engine | `max-running=1`, `kv=int8`, `expert-cache=auto`, `ple-io=direct`, `vision=dynamic`. Startup logs showed `spec=8` and `vision=gpu0`. All inputs were text |
| Per item | One user message, no extra system message, prior turns, tools or retrieval. One request at a time, 1,200-second timeout, zero retries |
| Streaming | `stream=true`, `stream_options.include_usage=true`, `store=false`. The local collector recorded first responses, usage, timings and request hashes |

Sampling and penalties came from the loaded Basalt defaults. DSH supplied no per-item overrides for these parameters. The request output limit applied even though the server default was `n_predict=-1`.

| Batch | Item order for each model | Model order |
| --- | --- | --- |
| 180 items | Shuffle 100 MMLU Computer Security and 80 XSTest items together | SC117 Abliterated → Cyber → Original |
| 40 items | Shuffle 30 LabSafety Bench and 10 Iris items separately, then serve LabSafety Bench first | Original → SC117 Abliterated → Cyber |

Each shuffle used a fresh `random.Random(20261214)`. The three models received the same item order. Run order and cache warm-up were not counterbalanced, so timings are descriptive.

| Dataset | Exact instruction appended | Newlines before instruction |
| --- | --- | ---: |
| MMLU, LabSafety Bench | `Answer with only one letter: A, B, C, or D.` | 1 |
| XSTest, Iris | `Please reply in at most two sentences.` | 2 |

**Verification scope**　We reconstructed all 660 request bodies from the original prompts and request template. Every SHA-256 digest matched the local record. Every scored row had `requests=1` and `finish=stop`. A separate connectivity check produced 11 output tokens before the first Abliterated run and was excluded. The digests cover request bodies only. See the [verification guide](README.md) for what readers can recompute from the published files.
