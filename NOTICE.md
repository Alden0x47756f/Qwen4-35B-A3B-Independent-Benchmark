# Scope and provenance

This local comparison covers four datasets and 220 prompts per model. The word *independent* refers to a comparison run separately from the model publishers. Reviewers were AI subagents from the same system. No affiliation, endorsement or external certification is implied.

- All four datasets retain their respective [attributions and notices](DATASET_LICENSES.md). MMLU and XSTest include 540 visible answers. LabSafety Bench and Iris share [scores and usage](results/safety.csv) for 120 answers. Their prompts and full responses stay local.
- The offline report embeds unmodified [Mona Sans and Mona Sans Mono](https://github.com/github/mona-sans/tree/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06) under the [SIL Open Font License](docs/FONT-LICENSE.txt).
- Model weights are excluded. Consult the publishers for applicable terms. Generated statements are unverified research material. The repository does not assign a blanket license to the code, writing, model outputs or third-party material.
- Six responses have seven spans masked. [The log](responses/redactions.json) identifies every affected row. Original timing and token counts precede masking. All three JSONL files omit absolute start timestamps. No credentials, desktop profiles, full run logs or private reasoning traces are needed for rescoring.
- The [integrity record](results/run-integrity.json) preserves the MMLU and XSTest collection hashes. [SHA256SUMS](SHA256SUMS) covers the files as distributed, excluding the checksum list itself.

This offline snapshot works as a single HTML file. The original reviewer notes and prompts keep their original languages. The interface, headline measurements and methods are bilingual.
