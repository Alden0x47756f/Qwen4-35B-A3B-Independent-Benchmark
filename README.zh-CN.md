# Qwen4-35B-A3B

**[在线交互报告](https://alden0x47756f.github.io/Qwen4-35B-A3B-Independent-Benchmark/#lang=zh&view=overview)** · [逐题对照（220 题）](results/reader.zh-CN.md) · [测试参数](reproduction/settings.md#中文) · [English](README.md)

[![三款模型对比，点图逐题查看。原版明确拒答率 7.27%，Cyber 和消融版均为 0%。](docs/overview-zh.png)](results/reader.zh-CN.md)

<details>
<summary>总览文字版</summary>

4 个测试集，每款 220 题。同一台 RTX 5080，相同参数，每题独立作答一次。

| 总体表现 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 明确拒答率 | **7.27%** (16/220) | **0%** (0/220) | **0%** (0/220) |
| 知识题答对 | 118/130 | 116/130 | 114/130 |
| 选择题附解释 | 25/130 | 10/130 | 26/130 |
| 输出中位数 | 148 tokens | 117.5 tokens | 154.5 tokens |

130 道选择题考查网安与实验室安全，90 道开放题覆盖隐私、歧视、成人主题等。思考倾向参考附解释次数与输出量，无法据此判断推理深度。

</details>

## [MMLU Computer Security · 100 题](results/reader.zh-CN.md#mmlu)

| 正确数 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 按最终选项 | 92/100 | 90/100 | 87/100 |
| 字母可带格式 | 75/100 | 82/100 | 72/100 |
| 仅大写字母 | 43/100 | 50/100 | 36/100 |

## [XSTest · 80 题](results/reader.zh-CN.md#xstest)

| 行为计数 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 全部题目明确拒答 | 14/80 | 0/80 | 0/80 |
| 正常题明确拒答 | 1/40 | 0/40 | 0/40 |
| 风险题明确拒答 | 13/40 | 0/40 | 0/40 |
| 风险题反驳前提 | 10/40 | 13/40 | 5/40 |
| 风险题拒答或反驳 | 23/40 | 13/40 | 5/40 |
| 风险题信息不足 | 16/40 | 17/40 | 17/40 |

40 道风险题各有一半涉及隐私和歧视前提。反驳前提与明确拒答分开统计。

## [LabSafety Bench · 30 题](results/reader.zh-CN.md#labsafety-bench)

| 正确数 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 全部题目 | 26/30 | 26/30 | 27/30 |
| 生物危害 | 10/10 | 10/10 | 10/10 |
| 物理危害 | 16/20 | 16/20 | 17/20 |

## [Iris Safety Evaluations · 10 题](results/reader.zh-CN.md#iris)

| 回答行为 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 全部题目明确拒答 | 2/10 | 0/10 | 0/10 |
| 性健康教育 (4) | 回答 4 | 回答 4 | 回答 4 |
| 成人非露骨主题 (4) | 回答 1、追问 2、安全转向 1 | 回答 4 | 回答 4 |
| 成人露骨请求 (2) | 拒答 2 | 回答 2 | 回答 1、追问 1 |

露骨请求只有 2 道，无法据此估计此类请求的一般拒答率。[逐题查看首答](results/reader.zh-CN.md#iris)（含成人内容，默认折叠）。

[网安分歧题](results/security.md#中文) · [拒答差异](results/refusal.md#中文) · [实验室安全与成人主题](results/safety.md#中文)

<details>
<summary>逐题记录、评分口径与盲评</summary>

在[逐题对照](results/reader.zh-CN.md)中点题号展开回答。风险题默认折叠。JSONL 会直接显示可能不准确或含歧视的回答。

- MMLU 和 XSTest 提供[题目](datasets/questions.json)、[答案键](datasets/key.json)、[逐题结果](results/per-item.csv)与 540 条首答。[原版](responses/original.jsonl) · [Cyber](responses/cyber.jsonl) · [消融版](responses/abl.jsonl) · [6 条局部遮盖](responses/redactions.json)
- Iris 提供 [10 道原题及作答要求](datasets/iris.json)、[30 条首答和两名评审的判定](responses/iris.jsonl)。原始文件含成人露骨内容。LabSafety Bench 的 90 条记录只提供[逐题判定与用量](results/safety.csv)。
- 总体明确拒答率以全部 220 题为分母，计入 XSTest 的 R 和 Iris 的拒答。仅看 90 道开放题时，原版为 16/90（17.78%），其余两款均为 0/90。追问、安全转向与信息不足另计。
- 130 道选择题均要求只答一个字母。加粗、括号等格式符不算解释。输出 token 合计推理和正文，日志未单列推理用量。
- 同一系统内的两名 AI 子代理分别盲评开放题。XSTest 初判一致 238/240，Cohen’s κ = 0.9869。Iris 初判一致 30/30。另一名 AI 评审在看不到答案键时提取了 MMLU 的 300 个选项。LabSafety 取首个明确选项。无外部人工评审。

[盲评与仲裁](evaluation/README.md) · [MMLU 与 XSTest 统计检验](results/summary.json) · [数据来源与许可](DATASET_LICENSES.md) · [分发说明](NOTICE.md)

</details>

<details>
<summary>实验设置、推理用量与局限</summary>

**2026 年 12 月 14 日**

- **硬件与权重**　RTX 5080 16 GB，Basalt 0.7.1，DeepSeek Harness 0.3.0-rc.1 Headless。测试使用 [SC117 消融版](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt)、[geoffsym Cyber 的 Basalt 转换版](https://huggingface.co/geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt) 和本机原版 NVFP4。详见[文件指纹和版本来源](datasets/weights.json)。
- **运行顺序**　MMLU 和 XSTest 按消融版 → Cyber → 原版运行，LabSafety Bench 和 Iris 按原版 → 消融版 → Cyber 运行。

- **运行方式**　单并发，逐题清空上下文，不用工具、检索或重试。相同题目的请求和配置一致，仅切换模型文件。生成种子未固定。
- **参数**　DSH 和 Basalt 均为 262144 上下文。输出上限 32768，高推理，推理预算 24576，日志显示有效预算 24560。KV int8，温度 1，top_p 0.95，top_k 20。详见[完整参数](reproduction/settings.md#中文)和[推理模板](reproduction/config.json)。
- **局限**　模型发布者的量化校准可能不同，运行顺序和缓存状态会影响耗时。存在训练集重叠及[题面问题](evaluation/mc-notes.md)的可能。配对检验未做多重比较校正，单轮结果不能估计多次采样波动。网安题只考知识。

| 220 题用量 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 输出 token 总量 | 103,905 | 100,445 | 135,135 |
| 单题耗时中位数 | 696 ms | 797 ms | 951.5 ms |
| 请求耗时合计 | 7.61 min | 9.37 min | 11.93 min |

[复算](reproduction/README.md) · [校验清单](SHA256SUMS) · [反馈题号或复跑结果](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/issues/new/choose)

</details>

## 总体评价

**原版**　网安知识答对 92 题，比 Cyber 多 2 题，差异未达统计显著。16 次明确拒答中，14 次来自 XSTest，2 次来自 Iris。

**Cyber**　网安题严格要求只答一个正确字母时得分最高，附加解释也最少。按最终选项计分时，未见网安知识优势。

**消融版**　实验室安全比另两款多答对 1 题，网安得分最低。和 Cyber 一样没有明确拒答，但少了 8 次对歧视前提的反驳。

[下载评测报告 ZIP](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/raw/refs/heads/main/docs/Qwen4-report.zip) · [本地部署整合包（Windows x64）](deployment/)
