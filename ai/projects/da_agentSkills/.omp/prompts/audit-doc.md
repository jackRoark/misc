---
description: Run the two-stage doc-analyzer + doc-verifier audit and save a Markdown report
---
Execute the full `doc-audit` pipeline for the input and question below:

**Input / Question**: $ARGUMENTS

Steps:
1. Use the `task` tool to run `doc-analyzer` on the provided file or pasted paragraphs using `things-to-look-for.md`.
2. Use the `task` tool to run `doc-verifier` on the original text, question, `things-to-look-for.md`, and `doc-analyzer`'s full output.
3. Merge the primary analysis and the independent verification audit into one clean final report, display it in the terminal, and write it to `reports/audit-report.md` (or a filename matching the input file).
