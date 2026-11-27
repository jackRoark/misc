---
name: doc-audit
description: Analyze a two-paragraph document for grammar, spelling, factual accuracy, and question alignment, then produce a structured audit report.
---

# Two-Paragraph Document Audit Workflow

Follow every step below in strict order when auditing a two-paragraph document against a target question and rubric.

## Inputs Required
1. **Source Text**: Two paragraphs (read from the provided file path or taken directly from the prompt).
2. **Target Question**: The question the paragraphs are attempting to answer.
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
- Read `things-to-look-for.md` and explicitly confirm how your 2–3 sentence explanation addresses each required item on that checklist.

## Output Format
Return clean Markdown using these exact headings:
- `## 1. Grammar Recommendations`
- `## 2. Spell Check & Fixes`
- `## 3. Fact Check`
- `## 4. Paragraph Comparison & Choice`
- `## 5. Rubric Checklist Confirmation`
