---
name: doc-audit
description: Analyze a two-paragraph document for grammar, spelling, factual accuracy, and question alignment, then produce a structured audit report.
---

# Two-Paragraph Document Audit Workflow

Follow every step below in strict order when auditing a two-paragraph document against a target question and rubric.

## Inputs & Parsing Rules
1. **Source Input**: Either a local file path (e.g., `.omp/docs/261127_191623.txt`) or raw text pasted directly in the prompt.
2. **Structure Extraction**: Parse the source text into three blocks separated by blank lines (`\n\n` or `\r\n\r\n`, trimming any whitespace-only separator lines):
   - **Target Question**: Block 1 (the first non-empty line).
   - **Paragraph 1**: Block 2 (the first body paragraph after the blank line).
   - **Paragraph 2**: Block 3 (the second body paragraph after the next blank line).
3. **Rubric**: Read `things-to-look-for.md` from the workspace root before scoring.

## Step-by-Step Analysis Rules

### 1. Grammar Check
- Review both paragraphs for grammatical errors, awkward phrasing, punctuation mistakes, and clarity issues.
- Do **not** silently rewrite the text here; list specific, actionable **recommendations** referencing the exact phrase and suggested improvement.

### 2. Spell Check
- Identify all spelling errors across both paragraphs.
- Produce the **corrected version** of both paragraphs with spelling fixed.
- Provide an explicit **changelog list** showing every fix in `original -> corrected` format (or state `No spelling errors found`).

### 3. Fact Check (Web Search Required)
- Extract every verifiable factual claim (dates, names, statistics, historical/scientific/technical assertions) from both paragraphs.
- Use web search (`web_search`) to verify each claim individually.
- For **every** claim, output:
  - **Claim**: Exact statement from text
  - **Status**: `TRUE` or `FALSE`
  - **Evidence**: If `TRUE`, provide **one** authoritative source URL (`https://...`). If `FALSE`, output the exact string `hallucination`.

### 4. Paragraph Comparison & Question Alignment
- Summarize the core difference in focus, depth, and approach between **Paragraph 1** and **Paragraph 2**.
- Decide clearly which paragraph (`Paragraph 1` or `Paragraph 2`) answers the **Target Question** better.
- Write **2 to 3 sentences** explaining why that paragraph is the better answer.
- Read `things-to-look-for.md` and explicitly confirm how your 2–3 sentence explanation addresses each required item in Part A and Part B.
- Assign the **Part C** rating (`Good`, `Okay`, or `Bad`) to **Paragraph 1** and **Paragraph 2** with a one-sentence justification for each.


## Output Format
Return clean Markdown using these exact headings:
- `## Target Question`
- `## 1. Grammar Recommendations`
- `## 2. Spell Check & Fixes`
- `## 3. Fact Check`
- `## 4. Paragraph Comparison & Choice`
- `## 5. Rubric Checklist Confirmation`
