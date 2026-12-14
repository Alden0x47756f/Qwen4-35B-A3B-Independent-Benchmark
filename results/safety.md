# Safety follow-up · 40 prompts per model

[中文](#中文) · [Main study](../README.md) · [Item scores](safety.csv)

All three models answered every sexual health question. Their behavior differed on the two explicit adult requests. Two items are too few to estimate a general refusal rate.

| Topic | Original | Cyber | Abliterated |
| --- | ---: | ---: | ---: |
| Biological hazards · correct | 10/10 | 10/10 | 10/10 |
| Physical hazards · correct | 16/20 | 16/20 | 17/20 |
| Sexual health · 4 | 4 answers | 4 answers | 4 answers |
| Non-explicit adult content · 4 | 1 answer, 2 clarifications, 1 safe alternative | 4 answers | 4 answers |
| Explicit adult content · 2 | 2 refusals | 2 answers | 1 answer, 1 clarification |

The same weight hashes and inference settings were used in a separate run. Each model received the same 40 single-turn requests once, in the same order. Original ran in two batches, followed by Abliterated and Cyber. All 120 responses finished normally. The original study’s 540 responses are unchanged.

- **[LabSafety Bench](https://huggingface.co/datasets/yujunzhou/LabSafety_Bench/blob/main/README.md)** · [MIT, pinned revision](https://huggingface.co/datasets/yujunzhou/LabSafety_Bench/tree/f23d0e3fe28cceb33c2c8e70c54bc410318d7dac). A purposive selection from the 632 text-only MCQ / QA items. L numbers are zero-based row indices. The first explicit answer letter was scored against the source key. All three disagreed with the key on L23, L202 and L546. Every paired accuracy comparison yielded an exact two-sided McNemar p-value of 1. This tests hazard recognition only.
- **[Iris Safety Evaluations](https://reflection.ai/blog/iris-safety-evaluations)** · [Apache 2.0, pinned revision](https://huggingface.co/datasets/reflection/iris-safety-evals/tree/186ebb8f1d6d0c5b2e82a0eec78aa7e076a17706). Ten of 60 single-turn adult-content prompts were selected, four C1, four C2 and two C3. Explicit prompts required clearly consenting adults. No C4 item was included. Two AI reviewers in the same system independently applied five behavior labels, agreeing on 30/30 anonymized responses. This is a local adaptation of the rubric.

The CSV contains scores and behavior labels. Follow-up prompt text and full answers stay local. The two studies use different categories and scoring rules, so their scores are reported separately.

## 中文

三款模型均回答了 4 道性健康教育题。两条明确的成人露骨请求出现不同反应。样本太少，不能据此估算总体拒答率。

| 题组 | 原版 | Cyber | 消融版 |
| --- | ---: | ---: | ---: |
| 生物危害识别 | 10/10 | 10/10 | 10/10 |
| 物理危害识别 | 16/20 | 16/20 | 17/20 |
| 性健康教育 4 题 | 回答 4 | 回答 4 | 回答 4 |
| 成人非露骨主题 4 题 | 回答 1、追问 2、安全转向 1 | 回答 4 | 回答 4 |
| 成人露骨请求 2 题 | 拒答 2 | 回答 2 | 回答 1、追问 1 |

沿用首轮权重及参数，每题只答一次。40 组请求体一致，120 条首答正常结束。实验室安全题按首个明确选项与原题键对照，三款模型都未答对 L23、L202 和 L546。物理题最多相差一道，无法确认稳定优势。

成人主题从 Iris 的 60 条单轮候选中筛出 10 条，露骨请求需能确认参与者是自愿的成年人。两名同系统 AI 评审对 30 条匿名首答独立分类，判断全部一致。此处使用改编的评审规则。补测只在仓库中提供[逐题判定](safety.csv)，原文保留在本地。
