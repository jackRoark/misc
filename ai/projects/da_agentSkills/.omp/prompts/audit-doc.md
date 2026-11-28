---
description: Run the mandatory two-stage doc-analyzer + doc-verifier audit and open in VS Code Preview
---
Execute the mandatory two-agent `doc-audit` pipeline for: **$ARGUMENTS**

Rules:
- Do NOT write the report file yourself. Only `doc-verifier` is permitted to write the final report.
- Input files live under `.omp/docs/` using `YYMMDD_HHMMSS.txt` naming (for example, `.omp/docs/261127_191846.txt`).

Steps:
1. Call `task` with agent `doc-analyzer` on `$ARGUMENTS`. Wait for its full analysis output.
2. Call `task` with agent `doc-verifier`, passing the original input, `doc-analyzer`'s full output, and the exact target output path:
   `D:\_\gitRepos\misc\ai\projects\da_agentSkills\.omp\reports\audit_report_REPORT_NAME.md` (replacing `REPORT_NAME` with the input basename without `.txt`, e.g., `261127_191846`, or `pasted` if pasted directly).
3. After `doc-verifier` confirms the file is written, run `bash` to open it in VS Code Preview:
   `code --new-window --profile "ReportPreview" "D:\_\gitRepos\misc\ai\projects\da_agentSkills\.omp\reports\audit_report_REPORT_NAME.md"`
4. Reply in the terminal with only one line: the saved file path, the `Verified by` model name, and the `PASS` / `NEEDS CORRECTIONS` verdict.
