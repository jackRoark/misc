
 One‑page‑doc analysis – an “agent + skill” architecture

 Below is a compact design that lets you run the same workflow dozens of times without hand‑rolling a Python script
 each time.  The same pattern can be reused for any “two‑paragraph comparison + fact‑check” task.

 ────────────────────────────────────────────────────────────────────────────────

 ### 1. High‑level diagram

 ┌───────────────────────┐     ▷──────────────────────────┐     ┌───────────────────────┐
 │                       │     │                          │     │                       │
 │ User (or CLI) drops a │     │                          │     │                       │
 │ .txt or .md file into │     │ B[omp starts – loads all │  ┌──┤           C           ├─────────────────┐
 │    ~\/omp\/inbox\/    │     │    discovered Skills     │  │  │                       │                 │
 │                       │     │                          │  │  │                       │              invoke
 └───────────────────────┘     ▷──────────────────────────┘  │  └───────────┬───────────┘                 │
                                                             │              │                             │
                                                             │           invoke                           │
                                          invoke─────────────┘              │                             │
                                             │                              │                             │
                                             ▼                              ▼                             ▼
                               ┌──────────────────────────┐     ┌───────────────────────┐     ┌───────────────────────┐
                               │                          │     │                       │     │                       │
                               │   Grammar‑Spell Skill    │     │    Fact‑Check Skill   │     │  Choice/Explain Skill │
                               │                          │     │                       │     │                       │
                               └─────────────┬────────────┘     └───────────┬───────────┘     └───────────┬───────────┘
                                             │                              │                             │
                                          output                         output                        output
                                             │                              │                             │
                                             │                              │                             │
                                             ▼                              ▼                             ▼
                               ┌──────────────────────────┐     ┌───────────────────────┐     ┌───────────────────────┐
                               │                          │     │                       │     │                       │
                               │                          │     │                       │     │                       │
                               │    Grammar & spelling    │     │    Fact‑check table   │     │ Choice + 2‑3 sentence │
                               │          report          │     │ (true/false + source) │     │     justification     │
                               │                          │     │                       │     │                       │
                               └──────────────────────────┘     └───────────────────────┘     └───────────┬───────────┘
                                                                                                          │
                                                                                                       confirm
                                                                                                          │
                                                                                                          │
                                                                                                          ▼
                                                                                              ┌───────────────────────┐
                                                                                              │                       │
                                                                                              │                       │
                                                                                              │  User reads “does it  │
                                                                                              │       match the       │
                                                                                              │   things‑to‑look‑for  │
                                                                                              │      checklist?”      │
                                                                                              │                       │
                                                                                              └───────────────────────┘

 All three sub‑skills are registered Skills (see §2).  The main agent simply calls them in order; the outputs are
 stitched together and presented to you.

 ────────────────────────────────────────────────────────────────────────────────

 ### 2. How the Skill pieces are built

 ┌─────────────────┬─────────────────────────────────────────┬────────────────────────┬───────────────────────────────┐
 │ Skill           │ What it does                            │ Key front‑matter       │ Typical tooling (inside omp)  │
 ├─────────────────┼─────────────────────────────────────────┼────────────────────────┼───────────────────────────────┤
 │ Grammar‑Spell   │ Runs a lightweight Language‑Tool /      │ name: grammar‑spell    │ omp’s read tool can feed the  │
 │ Skill           │ Hunspell check on the two paragraphs    │ description: Checks    │ text to the skill’s SKILL.md  │
 │                 │ and returns a list of corrections       │ grammar and spelling   │ body, which may call an       │
 │                 │ (grammar → “fix”, spelling →            │ of the supplied text.  │ external CLI (e.g.            │
 │                 │ “suggestion”).                          │                        │ language-tool --quiet) or use │
 │                 │                                         │                        │ an internal Python helper     │
 │                 │                                         │                        │ that is bundled with the      │
 │                 │                                         │                        │ skill.                        │
 ├─────────────────┼─────────────────────────────────────────┼────────────────────────┼───────────────────────────────┤
 │ Fact‑Check      │ For each simple fact (person, date,     │ name: fact‑check       │ The skill body can use the    │
 │ Skill           │ event, statistic) the skill searches a  │ description: Verifies  │ web‑search tool (or a local   │
 │                 │ trusted source (Wikipedia, a local KB,  │ simple factual claims  │ SQLite of “known facts”) and  │
 │                 │ or an MCP tool) and returns true/false  │ and supplies a source  │ return a JSON {claim,         │
 │                 │ + source URL or the label               │ or marks a             │ verdict, source}.             │
 │                 │ hallucination.                          │ hallucination.         │                               │
 ├─────────────────┼─────────────────────────────────────────┼────────────────────────┼───────────────────────────────┤
 │ Choice‑Explain  │ Reads the two paragraphs, the           │ name: paragraph‑choice │ The skill’s body is a small   │
 │ Skill           │ grammar/spell reports, and the          │ description: Selects   │ prompt that the main agent    │
 │                 │ fact‑check table, then (a) picks the    │ the clearer paragraph  │ sends to the LLM (the same    │
 │                 │ paragraph that best explains the topic  │ and explains why,      │ model you’re chatting with).  │
 │                 │ and (b) writes 2‑3 sentences justifying │ referencing the        │ The prompt contains:          │
 │                 │ the pick, explicitly referencing the    │ checklist.             │ • the two paragraphs          │
 │                 │ things‑to‑look‑for checklist.           │                        │ • the grammar/spell list      │
 │                 │                                         │                        │ • the fact‑check table        │
 │                 │                                         │                        │ • the checklist (e.g. “does   │
 │                 │                                         │                        │ it mention a verifiable       │
 │                 │                                         │                        │ source?, does it avoid weasel │
 │                 │                                         │                        │ words?, does it stay          │
 │                 │                                         │                        │ on‑topic?”). The LLM returns  │
 │                 │                                         │                        │ the chosen paragraph +        │
 │                 │                                         │                        │ justification.                │
 └─────────────────┴─────────────────────────────────────────┴────────────────────────┴───────────────────────────────┘

 All three skills are discovered at omp start‑up (see skills.md – they live under ~/.omp/agent/skills/ or any directory
 listed in skills.customDirectories).  Once discovered they appear in the session‑wide skill list and can be invoked
 from any agent (including sub‑agents) with the /skill:<name> command or the skill://<name> URL.

 ────────────────────────────────────────────────────────────────────────────────

 ### 3. The Agent side – how the main agent orchestrates

 1. Entry point – you (or a CLI alias) run omp --goal "analyse‑doc" or simply drop a file into ~/.omp/inbox.
 2. Main agent loads the three skills (they are already on the session’s skill list).
 3. Sequential invocation – the main agent sends the raw text to:
   - grammar‑spell → gets a markdown report.
   - fact‑check → gets a table of claims + verdicts.
   - paragraph‑choice → gets the chosen paragraph + 2‑3 sentence justification.
 4. Output assembly – the main agent formats a single reply that contains:
   - Grammar & spelling corrections (inline).
   - Fact‑check table (true/false + source).
   - The “better paragraph” and its justification.
   - A short “checklist confirmation” line (e.g. “All items on the Things‑to‑look‑for list are addressed”).
 5. User confirmation – you read the reply, verify the checklist line, and either accept or ask for a tweak (the agent
    can re‑run any skill if you request changes).

 Because the skills are session‑wide, any sub‑agent you spawn (via /task or the Hub) inherits the same skill list, so
 you could have a separate “proof‑reader” agent that only runs the grammar/spell skill, while a “researcher” agent runs
 only the fact‑check skill.  The main agent remains the orchestrator, but the work can be parallelised if you wish.

 ────────────────────────────────────────────────────────────────────────────────

 ### 4. Two ways to get the document into omp

 ┌──────────────────────┬────────────────────────────────────┬──────────────────────────┬─────────────────────────────┐
 │ Approach             │ How it works                       │ Pros                     │ Cons                        │
 ├──────────────────────┼────────────────────────────────────┼──────────────────────────┼─────────────────────────────┤
 │ A. omp pulls the     │ • Put the one‑page document (.txt  │ • No external script     │ • Relies on omp’s           │
 │ text from a folder   │ or .md) in a known folder, e.g.    │ needed.                  │ file‑reading capabilities   │
 │ (recommended for     │ ~/omp/inbox/.                      │ • All state (file path,  │ (fine for plain             │
 │ repeatability)       │ • The main agent uses read / glob  │ skill outputs, session   │ text/markdown).             │
 │                      │ at start‑up to locate the file, or │ history) stays inside    │ • If the doc contains       │
 │                      │ you can bind a custom slash        │ omp’s JSONL – you can    │ images or exotic formatting │
 │                      │ command /analyze‑doc <path>.       │ resume later with        │ you may need a quick        │
 │                      │ • The agent then runs the three    │ /resume.                 │ pre‑process, but a one‑page │
 │                      │ skills on the loaded content.      │ • Easy to script: a      │ text doc is native.         │
 │                      │                                    │ one‑liner omp --goal     │                             │
 │                      │                                    │ analyse‑doc.             │                             │
 ├──────────────────────┼────────────────────────────────────┼──────────────────────────┼─────────────────────────────┤
 │ B. Python + VS Code  │ • Write a small Python script that │ • Full control over      │ • You duplicate the logic   │
 │ driver               │ reads the file, runs               │ custom preprocessing,    │ that omp already provides   │
 │                      │ language‑tool, a local fact‑check  │ regexes, or proprietary  │ (grammar/spell, fact‑check, │
 │                      │ DB, and finally calls the          │ fact sources.            │ choice).                    │
 │                      │ OpenAI‑style API to pick the       │ • Can be run from any    │ • State (the two            │
 │                      │ better paragraph.                  │ IDE; you get IDE‑level   │ paragraphs, the checklist)  │
 │                      │ • The script writes a JSON summary │ debugging.               │ lives outside omp – you     │
 │                      │ and feeds that summary to omp      │                          │ must manually keep it in    │
 │                      │ (e.g. via /set‑system‑prompt or by │                          │ sync if you want to resume  │
 │                      │ starting a new session with --goal │                          │ or fork.                    │
 │                      │ "review this summary").            │                          │ • Extra overhead:           │
 │                      │                                    │                          │ script → JSON → omp → LLM   │
 │                      │                                    │                          │ round‑trip.                 │
 ├──────────────────────┼────────────────────────────────────┼──────────────────────────┼─────────────────────────────┤
 │ Hybrid               │ Keep a Python helper that only     │ • Handles PDFs / images  │ • One extra step, but still │
 │                      │ extracts plain‑text from weird     │ without needing the LLM  │ far simpler than rebuilding │
 │                      │ formats (PDF, scanned image OCR)   │ to parse them.           │ the whole analysis in       │
 │                      │ and then hand‑off the extracted    │ • Still enjoys omp’s     │ Python.                     │
 │                      │ text to omp via the “inbox”        │ skill‑based analysis     │                             │
 │                      │ folder.                            │ pipeline.                │                             │
 └──────────────────────┴────────────────────────────────────┴──────────────────────────┴─────────────────────────────┘

 Verdict: For the “dozens of times” scenario, approach A (omp pulls the file from a folder) is the cleanest.  You get:

 - a single source of truth (the JSONL session),
 - automatic resumability,
 - all the benefits of the skill system (grammar, fact‑check, choice) without maintaining separate Python pipelines,
 - the ability to add more skills later (e.g. style‑guide compliance, plagiarism check) without changing your workflow.

 If you already have a Python routine you love, you can still use it as a pre‑processor (option B‑hybrid) and then hand
 the cleaned text to omp; but for pure repeatability inside omp, the skill‑driven pipeline is the way to go.

 ────────────────────────────────────────────────────────────────────────────────

 ### 5. Quick “copy‑and‑paste” starter config

 Create the folder structure once:

 ```
~/.omp/agent/skills/
│
├─ grammar‑spell/
│   └─ SKILL.md
│
├─ fact‑check/
│   └─ SKILL.md
│
└─ paragraph‑choice/
    └─ SKILL.md
 ```

 Example grammar‑spell/SKILL.md

 ```markdown
name: grammar-spell
description: Checks grammar and spelling of the supplied text.

%%
# grammar‑spell body (executed by omp’s skill runner)
# The runner injects the variable `TEXT` containing the two paragraphs.
# You can call any CLI; here we use `language-tool` as an example.

```bash
language-tool --quiet --enableAutocorrect ${TEXT} 2>/dev/null | head -n 20
 ```

 %%

 ```

**Example `fact‑check/SKILL.md`**

```markdown
name: fact-check
description: Verifies simple factual claims and supplies a source or marks a hallucination.

%%
# The skill receives `TEXT` and a list of “claims” extracted by a tiny regex.
# It may use the built‑in web‑search tool or a local SQLite KB.
# Return JSON:
# {
#   "claims": [
#     {"text": "…, "verdict": "true|false|hallucination", "source": "URL or null"}
#   ]
# }
%%
 ```

 Example paragraph‑choice/SKILL.md

 ```markdown
name: paragraph-choice
description: Selects the clearer paragraph and explains why, referencing the checklist.

%%
# Prompt sent to the LLM (the same model you’re chatting with).
# The prompt contains:
#   • the two paragraphs
#   • the grammar‑spell report
#   • the fact‑check table
#   • a short checklist (e.g. "cites a verifiable source", "no weasel words", "stays on topic")
# The LLM returns:
#   • the chosen paragraph (verbatim)
#   • 2‑3 sentence justification
#   • a line “Checklist: all items addressed” (yes/no)

%%
# prompt template (illustrative)
 ```

 --- (the actual prompt is built by the main agent; the skill just defines the behaviour you want)```

 Once the three SKILL.md files are in place, restart omp (or run omp --restart).  The skills appear in omp skill list.

 You can then invoke the whole workflow from the command line:

 ```bash
omp --goal "analyse‑doc" ~/omp/inbox/my‑page.txt
 ```

 or, interactively, drop the file into the inbox folder and start omp; the main agent will automatically run the three
 skills and present the final report.

 ────────────────────────────────────────────────────────────────────────────────

 TL;DR

 ┌────────────────────┬───────────────────────────────┬───────────────────────────────────┬───────────────────────────┐
 │ What you need      │ How it’s built                │ Where it lives                    │ How you run it            │
 ├────────────────────┼───────────────────────────────┼───────────────────────────────────┼───────────────────────────┤
 │ Grammar + spell    │ grammar‑spell Skill (         │ ~/.omp/agent/skills/grammar‑spell │ Main agent calls it;      │
 │ check              │ LanguageTool or Hunspell )    │ /SKILL.md                         │ report appears in output  │
 ├────────────────────┼───────────────────────────────┼───────────────────────────────────┼───────────────────────────┤
 │ Fact‑check         │ fact‑check Skill (web‑search  │ ~/.omp/agent/skills/fact‑check/SK │ Main agent calls it;      │
 │                    │ or local KB)                  │ ILL.md                            │ table of true/false +     │
 │                    │                               │                                   │ source appears            │
 ├────────────────────┼───────────────────────────────┼───────────────────────────────────┼───────────────────────────┤
 │ Choose better      │ paragraph‑choice Skill (LLM   │ ~/.omp/agent/skills/paragraph‑cho │ Main agent calls it; 2‑3  │
 │ paragraph +        │ prompt)                       │ ice/SKILL.md                      │ sentence justification +  │
 │ justification      │                               │                                   │ checklist confirmation    │
 │                    │                               │                                   │ appears                   │
 ├────────────────────┼───────────────────────────────┼───────────────────────────────────┼───────────────────────────┤
 │ Orchestration      │ Main agent (session‑wide) –   │ No extra config; skills are       │ omp --goal "analyse‑doc"  │
 │                    │ sequential invoke of the      │ auto‑loaded                       │ <file> or drop file in    │
 │                    │ three skills, then formatting │                                   │ inbox                     │
 ├────────────────────┼───────────────────────────────┼───────────────────────────────────┼───────────────────────────┤
 │ Document source    │ omp reads the file from a     │ ~/omp/inbox/ (or any path you     │ One‑liner CLI or          │
 │                    │ folder (recommended)          │ pass)                             │ drag‑and‑drop             │
 ├────────────────────┼───────────────────────────────┼───────────────────────────────────┼───────────────────────────┤
 │ Alternative        │ Python + VS Code driver (if   │ Separate script, then hand‑off    │ More control, but you     │
 │                    │ you need custom               │ JSON to omp                       │ duplicate the analysis    │
 │                    │ preprocessing)                │                                   │ logic and lose automatic  │
 │                    │                               │                                   │ resumability              │
 └────────────────────┴───────────────────────────────┴───────────────────────────────────┴───────────────────────────┘

 Bottom line:
 - Design: three focused Skills + a Main Agent that invokes them in order.
 - Interaction: Main agent → Skill → report → stitch → final reply.
 - File source: omp pulling the one‑page doc from a folder is the simplest, most repeatable way; Python/VS Code is only
   needed if you have non‑text formatting to strip first.

 You now have a fully‑specified architecture you can copy‑paste, a folder layout, and a one‑command workflow that will
 survive reboots, resumes, and forked sessions. Happy proof‑reading!
