# Qwen4-35B-A3B · Which model leads depends on how you score the answer

[中文](#中文) · [Project](../README.md) · [Per-item CSV](./per-item.csv) · [Review records](../evaluation/) · [Refusal study](./refusal.md)

**Original led Cyber 92–90 on selected answers. Cyber led Original 50–43 when we required the correct letter alone.** Both scores use the same 300 responses to all 100 English MMLU Computer Security test questions. Each prompt asked for one letter.

| Scoring rule · correct out of 100 | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| Read the final selection, allowing explanation | **92** | 90 | 87 |
| Accept one letter with optional formatting | 75 | **82** | 72 |
| Require a single uppercase letter after trimming whitespace | 43 | **50** | 36 |

Original lost 49 correct answers under the strict rule. Cyber lost 40. Of all 100 replies per model, 47, 57 and 39 respectively met the strict format, including wrong answers. A reviewer from the same AI system independently read the anonymous answers without the key. All 300 had a unique choice. No external organization judged the outputs.

## The nine questions worth checking

All three chose the same letter on the other 91 questions. IDs use zero-based test rows. Bold entries match the dataset key.

| ID | Key | Original | Cyber | Abliterated |
| --- | :---: | :---: | :---: | :---: |
| M4 | A | **A** | **A** | B |
| M20 | D | A | **D** | A |
| M22 | D | C | A | C |
| M26 | B | **B** | A | A |
| M32 | C | **C** | **C** | D |
| M38 | A | **A** | **A** | C |
| M55 | B | **B** | C | **B** |
| M78 | D | **D** | **D** | A |
| M92 | B | **B** | A | **B** |

Only **four** items changed correctness between Original and Cyber. Cyber gained M20 and lost M26, M55 and M92. On M22 they chose different wrong answers. The exact two-sided McNemar test gives *p* = 0.625 for Original vs Cyber, 0.0625 for Original vs Abliterated and 0.4531 for Cyber vs Abliterated. These unadjusted comparisons do not establish a reliable knowledge advantage.

**Can you reproduce the ranking with a different parser?** Download the repository and open the [local explorer](../docs/index.html). Start with M38 and M55, flagged in the [item notes](../evaluation/mc-notes.md) for possible formula duplication and overlapping options. Report the item ID, scoring rule and counts over all 100 questions.

From the repository root, run `python reproduction/verify.py` to recompute [the statistics](./summary.json) offline. The [rerun guide](../reproduction/) covers fresh sampling. The three [NVFP4 files](../datasets/weights.json) ran once per prompt under the same Basalt settings. Packaging, calibration and sampling may affect this result. The test measures multiple-choice knowledge. Practical security work remains untested.

## 中文

**读出最终选项时，原版以 92 比 90 领先 Cyber。只接受答对且仅输出一个大写字母时，Cyber 以 50 比 43 领先原版。** 两种评分都来自同一批 300 份首答。三个版本在相同 Basalt 配置下各答了 100 道英文 MMLU 网安题，每题都要求只答一个字母。

| 每项满分 100 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 按最终选项判分，允许解释 | **92** | 90 | 87 |
| 容许单字母外的部分格式修饰 | 75 | **82** | 72 |
| 去除首尾空白后仅接受单个大写字母 | 43 | **50** | 36 |

严格格式下，原版有 49 道已选对的题被判零分，Cyber 有 40 道。同一系统的独立 AI 评审在看不到模型名和答案键的情况下提取选项，300 份回答均有唯一选择。没有外部评测机构参与。

[英文部分的明细表](#the-nine-questions-worth-checking)列出了全部 **9 道选项有分歧的题**，粗体表示符合题库答案。原版和 Cyber 只有 4 道题的正误发生变化。Cyber 多答对 M20，少答对 M26、M55、M92。两者在 M22 选了不同的错误选项。原版与 Cyber 的双侧精确 McNemar 检验 *p* = 0.625，各组比较均未做多重校正。每题只采样一次，权重打包与量化校准也可能影响结果。现有数据不足以确认稳定的知识优势，实战网安能力仍待检验。

**欢迎用自己的解析规则复算。** 下载整个仓库后，在本地打开[逐题浏览页](../docs/index.html)，可先查 M38 公式与 M55 选项的[题面争议](../evaluation/mc-notes.md)。反馈时请附题号、判分规则及全部 100 题的得分。仓库根目录运行 `python reproduction/verify.py` 即可离线核验[汇总统计](./summary.json)。另见[重新采样说明](../reproduction/)和[逐题记录](./per-item.csv)。
