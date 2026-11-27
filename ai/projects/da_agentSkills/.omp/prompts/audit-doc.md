---
description: Run the two-stage doc-analyzer + doc-verifier audit on a question + two-paragraph input and save a Markdown report
---
Execute the full `doc-audit` pipeline for the input below:

**Input**: $ARGUMENTS

Input Format Rules:
- If `$ARGUMENTS` is a file path (such as `docs/doc01.txt`), read that file. Otherwise, treat `$ARGUMENTS` as pasted text.
- The first line/block is the **Target Question**, followed by a blank line, **Paragraph 1**, another blank line, and **Paragraph 2**.

Steps:
1. Use the `task` tool to run `doc-analyzer` on the input and `things-to-look-for.md`.
2. Use the `task` tool to run `doc-verifier` on the original input, `things-to-look-for.md`, and `doc-analyzer`'s full output.
3. Merge the primary analysis and the independent verification audit into one clean final report, display it in the terminal, and save it to `reports/<input-basename>-report.md` (for example, `reports/doc01-report.md` for `docs/doc01.txt`, or `reports/pasted-report.md` if pasted directly).
4. Run a `bash` command to open the exact saved file in a standalone VS Code Markdown Preview window (replacing `REPORT_NAME` with the actual filename, such as `doc01`):
   `code --new-window --profile "ReportPreview" "D:\_\gitRepos\misc\ai\projects\da_agentSkills\.omp\reports\audit_report_REPORT_NAME.md"`
