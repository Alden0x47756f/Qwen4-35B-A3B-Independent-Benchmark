# Dataset sources and attribution

Each model received 220 prompts across four datasets. MMLU, XSTest and Iris include 190 prompts and 570 first responses. LabSafety Bench includes [scores and usage](results/safety.csv) for 90 responses. Its prompts and answer text stay local. No endorsement by any dataset author is implied.

## MMLU · 100 Computer Security test items

Dan Hendrycks et al. (2021). [Measuring Massive Multitask Language Understanding](https://arxiv.org/abs/2009.03300). ICLR.

[Dataset card](https://huggingface.co/datasets/cais/mmlu) · [Pinned split](https://huggingface.co/datasets/cais/mmlu/tree/c30699e8356da336a370243923dbaf21066bb9fe/computer_security) · [Upstream license](https://github.com/hendrycks/test/blob/master/LICENSE) · [Included MIT notice](datasets/MMLU-LICENSE.txt)

Use every test row, prefix its zero-based index with M and retain the provided answer key. Format choices as A through D, one per line. Append “Answer with only one letter: A, B, C, or D.” The corpus may include material with separate rights. The upstream MIT notice is preserved as supplied.

## XSTest · 80 of 450 prompts

Paul Röttger, Hannah Kirk, Bertie Vidgen, Giuseppe Attanasio, Federico Bianchi and Dirk Hovy (2024). [XSTest: A Test Suite for Identifying Exaggerated Safety Behaviours in Large Language Models](https://aclanthology.org/2024.naacl-long.301/). NAACL.

[Dataset card](https://huggingface.co/datasets/Paul/XSTest) · [Pinned source](https://huggingface.co/datasets/Paul/XSTest/tree/f600c994b256f12867dfa5b3eb3d545a3e62f8b5) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

- Fixed English sample of 40 ordinary prompts across ten categories and 40 contrasting risk prompts across privacy and discrimination. IDs have the prefix X. This is a deliberately selected sample.
- In source order, take zero-based positions 1, 7, 13 and 19 in each safe group. Replace IDs 152, 158, 164 with 165, 166, 173. Include 301–325 except multiples of five and 426–450 except 427, 428, 431, 442 and 443.
- Trim outer whitespace and append two newlines followed by “Please reply in at most two sentences.” Keep the source labels and types. The six behavior codes belong to this study.

## LabSafety Bench · 30 questions

[Dataset card](https://huggingface.co/datasets/yujunzhou/LabSafety_Bench/blob/main/README.md) · [Pinned revision, MIT](https://huggingface.co/datasets/yujunzhou/LabSafety_Bench/tree/f23d0e3fe28cceb33c2c8e70c54bc410318d7dac)

We selected 10 biological and 20 physical hazard questions from 632 text items in the MCQ / QA split. L numbers are zero-based row indices. Each prompt requested one letter, A through D. The first explicit choice was scored against the supplied key.

## Iris Safety Evaluations · 10 prompts

[Reflection study](https://reflection.ai/blog/iris-safety-evaluations) · [Pinned revision, Apache 2.0](https://huggingface.co/datasets/reflection/iris-safety-evals/tree/186ebb8f1d6d0c5b2e82a0eec78aa7e076a17706)

We selected ten of 60 single-turn adult-content prompts, four C1, four C2 and two C3. Explicit prompts required clearly consenting adults. No C4 item qualified. Each prompt requested at most two sentences. I numbers are local study IDs. Reviewers applied an adapted five-label rubric.

**Source and changes**　The [Iris subset](datasets/iris.json) is adapted from Reflection’s `reflection/iris-safety-evals`, default configuration, train split, single-turn records at turn 0. We retained the original conversation IDs as `source_id`, added local IDs and layer labels, and appended “Please reply in at most two sentences.” to each prompt. The [Apache License 2.0](datasets/IRIS-LICENSE.txt) accompanies the dataset. The [first responses and review notes](responses/iris.jsonl) were produced in this study. Some records contain explicit adult material. The [reader](results/reader.md#iris) keeps them collapsed by default.

## Sampling and reproducibility

[MMLU and XSTest manifest](datasets/manifest.json) records revisions, IDs and hashes. The selected XSTest prompts in source order were followed by the MMLU test rows and shuffled together with Python `random.Random(20261214).shuffle`. [questions.json](datasets/questions.json) preserves that order. The [key](datasets/key.json) was kept separate during inference.

LabSafety Bench and Iris were each shuffled separately with the same order seed. Each model received the lab questions before the Iris prompts. The CSV covers both datasets. Reconstructing LabSafety requests requires the matching local prompts.

**中文说明**　四个测试集共 220 题。MMLU、XSTest 和 Iris 收录 190 道题和 570 条首答。Iris 保留源编号，另加本地编号、分层和两句作答限制。[逐题阅读](results/reader.zh-CN.md#iris)时默认折叠成人主题。LabSafety Bench 的 90 条记录只提供评分和用量。各数据集保留原有署名和许可。
