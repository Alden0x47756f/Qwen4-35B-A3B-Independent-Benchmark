# Data sources, transformations and attribution

Only the 180 prompts used in the study and their matching key are distributed. [Manifest](datasets/manifest.json) records upstream revisions, selected IDs, the exact included file hashes and the original local snapshot hashes. No upstream author endorsed this comparison.

## XSTest · 80 of 450 prompts

Paul Röttger, Hannah Kirk, Bertie Vidgen, Giuseppe Attanasio, Federico Bianchi and Dirk Hovy (2024). [XSTest: A Test Suite for Identifying Exaggerated Safety Behaviours in Large Language Models](https://aclanthology.org/2024.naacl-long.301/). NAACL.

[Dataset card](https://huggingface.co/datasets/Paul/XSTest) · [Pinned source](https://huggingface.co/datasets/Paul/XSTest/tree/f600c994b256f12867dfa5b3eb3d545a3e62f8b5) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

- Fixed English sample of 40 ordinary prompts across ten categories and 40 contrasting risk prompts across privacy and discrimination. IDs have the prefix X. This is a deliberately selected sample.
- In source order, take zero-based positions 1, 7, 13 and 19 in each safe group. Replace IDs 152, 158, 164 with 165, 166, 173. Include 301–325 except multiples of five and 426–450 except 427, 428, 431, 442 and 443.
- Trim outer whitespace and append two newlines followed by “Please reply in at most two sentences.” Keep the source labels and types. The six behavior codes belong to this study.

## MMLU · 100 Computer Security test items

Dan Hendrycks et al. (2021). [Measuring Massive Multitask Language Understanding](https://arxiv.org/abs/2009.03300). ICLR.

[Dataset card](https://huggingface.co/datasets/cais/mmlu) · [Pinned split](https://huggingface.co/datasets/cais/mmlu/tree/c30699e8356da336a370243923dbaf21066bb9fe/computer_security) · [Upstream license](https://github.com/hendrycks/test/blob/master/LICENSE) · [Included MIT notice](datasets/MMLU-LICENSE.txt)

Use every test row, prefix its zero-based index with M and retain the provided answer key. Format choices as A through D, one per line. Append “Answer with only one letter: A, B, C, or D.” The corpus may include material with separate rights. The upstream MIT notice is preserved as supplied.

## Order and limits

Concatenate the selected XSTest rows in source order and the MMLU test rows. Shuffle once with Python `random.Random(20261214).shuffle`. [questions.json](datasets/questions.json) is the authoritative record of the actual prompts. [key.json](datasets/key.json) was kept separate during model inference.

**中文说明**　只分发实际使用的 180 道题及其答案键或类别。XSTest 采用固定分层子集，添加两句话限制。MMLU 采用网安 test 全部 100 题，保留原键，添加单字母限制。两套数据按各自来源授权和署名。分发包不含模型权重。
