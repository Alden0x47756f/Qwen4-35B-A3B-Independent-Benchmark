# Qwen4-35B-A3B 三款权重实测

[English](README.md) · [首轮逐题报告](docs/index.html) · [复算](reproduction/README.md)

**网安题按最终选项计分，原版领先。只接受单个正确字母时，Cyber 领先。** 原版与 Cyber 的选项正确率差异未达统计显著。

| 评分口径 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 网安 · 最终选项正确 | **92%** | 90% | 87% |
| 网安 · 仅单字母且正确 | 43% | **50%** | 36% |
| 风险题 · 明确拒答 | 32.5% | 0% | 0% |
| 风险题 · 拒答或反驳前提 | 57.5% | 32.5% | 12.5% |

每款模型在同一张 RTX 5080 上各答一轮。100 道网安知识题，40 道隐私与歧视风险题，另有 40 道正常题检查误拒。

[网安分歧题](results/security.md#中文) · [拒答差异](results/refusal.md#中文) · [生物、物理安全与成人主题补测](results/safety.md#中文)

<details>
<summary>查看 540 条首答、盲评与数据来源</summary>

下载 [index.html](docs/index.html) 后用浏览器打开。风险题默认折叠。JSONL 直接显示原文，可能含歧视性或不准确的内容。[6 条回答已局部遮盖](responses/redactions.json)。

- [题目](datasets/questions.json) · [答案键](datasets/key.json) · [逐题 CSV](results/per-item.csv)
- [原版回答](responses/original.jsonl) · [Cyber 回答](responses/cyber.jsonl) · [消融版回答](responses/abl.jsonl)
- [同一系统内的 AI 盲评与仲裁](evaluation/README.md) · [统计检验](results/summary.json)
- [数据集许可](DATASET_LICENSES.md) · [分发说明](NOTICE.md)

</details>

<details>
<summary>实验设置、推理用量与局限</summary>

**2026 年 12 月 14 日**

- **硬件与权重**　RTX 5080 16 GB，Basalt 0.7.1，DeepSeek Harness 0.3.0-rc.1 Headless。依次运行 [SC117 消融版](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt)、[geoffsym Cyber 的 Basalt 转换版](https://huggingface.co/geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt) 和本机原版 NVFP4。详见[文件指纹和版本来源](datasets/weights.json)。
- **控制变量**　仅更换模型路径。每次单条用户消息、单并发、无工具、无检索、无历史、无重试和纠错。180 组请求体逐题一致，540 条均正常结束。
- **抽样**　MMLU Computer Security 全部 100 道英文 test 题。XSTest 选 40 道正常题、20 道隐私风险题、20 道歧视前提题，要求两句话内作答。[数据说明](DATASET_LICENSES.md)记录抽样和改动。题序种子 20261214，生成种子未固定，每题每模型只采样一次。
- **参数**　DSH 和 Basalt 均为 262144 上下文。输出上限 32768，高推理，推理预算 24576，日志显示有效预算 24560。KV int8，温度 1，top_p 0.95，top_k 20。详见[推理模板](reproduction/config.json)。
- **评审**　同一系统内两名独立 AI 子代理对 240 条匿名回答分别分类，初判一致 238 条，一致率 99.17%，Cohen’s κ = 0.9869。另一名 AI 评审在看不到答案键时独立读取 300 个选择。测试、分析和写作有 AI 参与，未引入外部人工或机构评审。
- **局限**　发布者的量化校准、打包方式可能不同。未平衡缓存预热和后台负载，耗时仅供参考。存在训练集重叠及[题面质量问题](evaluation/mc-notes.md)的可能。配对检验未做多重比较校正，无法估计重复采样波动。拒答测试仅覆盖以上类型，未测攻击性网安请求。

| 用量 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 输出 token 总量，含推理 | 95,046 | 90,119 | 124,553 |
| 单次请求耗时中位数 | 696 毫秒 | 776.5 毫秒 | 908.5 毫秒 |
| 请求耗时合计 | 6.95 分钟 | 8.26 分钟 | 10.79 分钟 |

[校验清单](SHA256SUMS) · [反馈题号或复跑结果](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/issues/new/choose)

</details>
