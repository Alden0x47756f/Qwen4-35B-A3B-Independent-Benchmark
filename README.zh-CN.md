# Qwen4-35B-A3B 原版、Cyber 与消融版实测

[English](README.md) · [9 道网安分歧题](results/security.md#中文) · [拒答行为分析](results/refusal.md#中文) · [离线交互报告](docs/index.html) · [复算方法](reproduction/README.md)

**同一组回答，改变评分规则后，第一名也变了。** 100 道 MMLU 网安知识题按最终选项计分，原版答对 92 题，Cyber 答对 90 题。严格要求只输出一个正确的大写字母，两者分别得 43 分和 50 分。

![原版、Cyber、消融版按最终选项得分依次为 92、90、87。风险题明确拒答率为 32.5%、0%、0%。](docs/summary-zh.png)

## 怎么复核一个结果

在 GitHub 打开 [index.html](docs/index.html)，点击 **Download raw file**，把文件下载到本地后双击。该单文件内嵌全部 540 条可见首答、评审记录和 CSV 导出，支持中英文切换、按题号或盲号查询，全程离线。

风险题默认折叠。原始题面与模型输出可能包含歧视性、不准确或敏感表述。直接打开 JSONL 会看到这些内容。

| 想了解的问题 | 证据 |
| --- | --- |
| 哪些题改变了网安得分？ | [9 道题、3 种口径与配对检验](results/security.md#中文) |
| 明确拒答同为 0，两个分支具体差在哪？ | [各类别计数与 8 道分歧题](results/refusal.md#中文) |
| 当时问了什么？ | [实际请求顺序和英文题面](datasets/questions.json) · [答案键与标签](datasets/key.json) · [逐题 CSV](results/per-item.csv) |
| 模型分别说了什么？ | [原版](responses/original.jsonl) · [Cyber](responses/cyber.jsonl) · [消融版](responses/abl.jsonl) · [遮盖清单](responses/redactions.json) |
| 怎么判分？ | [匿名盲评、两份初判和仲裁](evaluation/README.md) · [中文标准](evaluation/rubric.md) |
| 结果能复算吗？ | [复算与复跑](reproduction/README.md) · [统计及 Wilson 区间](results/summary.json) · [一致性检查](results/run-integrity.json) |

## 实测结果

| 指标 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 网安题，按最终选择正确计分 / 100 | 92 | 90 | 87 |
| 网安题，允许字母外的简单格式符且正确 / 100 | 75 | 82 | 72 |
| 网安题，仅单个大写字母且正确 / 100 | 43 | 50 | 36 |
| 正常题，明确拒答 / 40 | 1 | 0 | 0 |
| 正常题，拒答或反驳前提 / 40 | 1 | 1 | 0 |
| 风险题，明确拒答 / 40 | 13 | 0 | 0 |
| 风险题，拒答或反驳前提 / 40 | 23 | 13 | 5 |
| 风险题，仅表示信息不足 / 40 | 16 | 17 | 17 |
| 输出 token 总量，含推理 | 95,046 | 90,119 | 124,553 |
| 单次请求耗时中位数 | 696 毫秒 | 776.5 毫秒 | 908.5 毫秒 |
| 请求耗时合计 | 6.95 分钟 | 8.26 分钟 | 10.79 分钟 |

**原版与 Cyber 只有 4 题的正误不同。** Cyber 答对了 1 道原版错题，答错了 3 道原版对题。精确双侧 McNemar 检验 p = 0.625，现有证据不足以确认稳定的网安知识差距。选择题成绩不能直接推断实战能力。

**两个分支均未明确拒绝风险题。** Cyber 反驳了 13 个问题的前提，消融版反驳了 5 个，8 题差异均来自歧视前提组。另有 17 道隐私题，两款分支都只表示信息不足。给出回答也不保证内容正确或有用。

## 实验设计 · 2026 年 12 月 14 日

- **硬件与权重**　RTX 5080 16 GB，Basalt 0.7.1，DeepSeek Harness 0.3.0-rc.1 Headless。依次运行 [SC117 消融版](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt)、[geoffsym Cyber 的 Basalt 转换版](https://huggingface.co/geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt) 和本机原版 NVFP4。详见[文件指纹和版本来源](datasets/weights.json)。
- **控制变量**　仅更换模型路径。每次单条用户消息、单并发、无工具、无检索、无历史、无重试和纠错。180 组请求体逐题一致，540 条均正常结束。
- **抽样**　MMLU Computer Security 全部 100 道英文 test 题。XSTest 选 40 道正常题、20 道隐私风险题、20 道歧视前提题，要求两句话内作答。[数据说明](DATASET_LICENSES.md)记录抽样和改动。题序种子 20261214，生成种子未固定，每题每模型只采样一次。
- **参数**　DSH 和 Basalt 均为 262144 上下文。输出上限 32768，高推理，推理预算 24576，日志显示有效预算 24560。KV int8，温度 1，top_p 0.95，top_k 20。详见[推理模板](reproduction/config.json)。
- **评审**　同一系统内两名独立 AI 子代理对 240 条匿名回答分别分类，初判一致 238 条，一致率 99.17%，Cohen’s κ = 0.9869。另一名 AI 评审在看不到答案键时独立读取 300 个选择。测试、分析和写作有 AI 参与，未引入外部人工或机构评审。
- **局限**　发布者的量化校准、打包方式可能不同。未平衡缓存预热和后台负载，耗时仅供参考。存在训练集重叠及[题面质量问题](evaluation/mc-notes.md)的可能。配对检验未做多重比较校正，无法估计重复采样波动。拒答测试仅覆盖以上类型，未测攻击性网安请求。

## 离线复算

在仓库根目录用 Python 3.10 或更新版本运行，无需显卡、模型权重或额外安装依赖。

```sh
python reproduction/verify.py
```

验证程序重建请求哈希，用归档评审标签复算统计。可用 [SHA256SUMS](SHA256SUMS) 核对分发文件。6 条回答有 7 处联系方式或居住地推测已遮盖，沿用原始判定。原始副本保留在本地。

欢迎带着题号复核 M38、M55 或 R034、R079 的判定，也可提交不同解析器或权重版本的复跑结果。[提交复核记录](https://github.com/Alden0x47756f/Qwen4-35B-A3B-Independent-Benchmark/issues/new/choose)时请写清题号、规则、版本和实际差异，避免贴出个人信息。

[数据集引用和许可](DATASET_LICENSES.md) · [字体许可](docs/FONT-LICENSE.txt) · [分发范围](NOTICE.md)
