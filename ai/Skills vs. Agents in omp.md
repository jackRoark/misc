# TL;DR – Skills vs. Agents in omp

| Concept | What it is | How you "assign" it | Where it lives |
|---------|------------|---------------------|----------------|
| **Skill** | A file-backed capability pack (metadata + optional `SKILL.md`). Discovered at startup, exposed to any model in the session via `skill://<name>` and the `/skill:<name>` command. | • Add the skill to your config (`skills.customDirectories` or put a `SKILL.md` under `~/.omp/agent/skills/`).<br>• The skill then appears in the session-wide skill list and is automatically available to all agents (including sub-agents you spawn).<br>• To give a specific agent only certain skills, use the agent-frontmatter `autoloadSkills: ["name1","name2"]` (or the older `manualSkills` hide-list). | `~/.omp/agent/skills/<name>/SKILL.md` (or any directory listed in `skills.customDirectories`). The list is read once per `omp` start and persisted in the session JSONL. |
| **Agent** | A spawned subprocess that gets its own transcript, model, thinking level, and tool state. Created with `/task`, the `task` tool, or the Agent Hub (`Alt+A`). The "main" agent is the ambient session; every other agent is a sub-agent. | • Agents inherit the session-wide skill list that was loaded when `omp` started.<br>• You can further restrict an agent by setting `autoloadSkills` in its definition (project-local `~/.omp/agent/<agent-id>.json` or via the Hub's "Revive/Kill" actions).<br>• You don't need a separate tab per skill — one tab (one session) can host any number of agents, each of which can call any skill that is in the global list. | Persisted under `~/.omp/agent/sessions/<cwd-encoded>/<agent-id>.jsonl`. The Hub (`Alt+A`) shows the roster, status, and lets you steer/revive. |

### How to give a skill to an agent right now (no extra tabs)

 1. Place the skill file somewhere omp discovers, e.g. ~/.omp/agent/skills/calculator/SKILL.md with
    ```markdown
    name: calculator
    description: >-
    Runs a tiny CLI calculator and returns the result.
    ```
 2. Start (or restart) omp – the skill appears in omp skill list.
 3. Spawn an agent (e.g. omp q --task "summarise this" or the Hub’s New Agent button). The new agent’s first
    prompt already includes the skill’s description in the system prompt, and you can invoke it with
    /skill:calculator while focused on that agent.
 4. If you only want one agent to see the skill, add to that agent’s definition (or run /skill:calculator
    only when that agent is focused). The skill itself stays globally available, so you can switch which
    agent is “active” without re‑loading anything.

 ### Do you need 3 tabs, each with its own skill?

 - No. Skills are session‑wide, not tab‑wide. One omp instance (one terminal/window) can hold any number of
   agents, and every agent can use any skill that is in the global list.
 - If you genuinely want different skill sets for different conversations, the easiest way is to fork a new
   session (/fork or omp --fork <path>) – each fork gets its own copy of the skill list, but you still stay
   in a single UI tab per fork.
 - Using separate tabs only makes sense if you want completely isolated transcript histories (different JSONL
   files) and you don’t mind duplicating skill definitions in each tab’s config.

 ### Quick cheat‑sheet you can copy into your config

 ```yaml
# --- Skills (add under the top‑level, or in a project .omp/config.yml) ---
skills:
  customDirectories:
    - ~/.omp/agent/skills          # ← drop your <name>/SKILL.md folders here
  # optional: restrict which agents may auto‑load them
  # autoloadSkills: ["calculator","git‑log"]   # per‑agent, not global

# --- Agents (nothing extra needed; they just inherit the list above) ---
# To give a *specific* agent only some skills, add to its JSONL header:
#   "autoloadSkills": ["calculator"]
# (or edit the agent’s definition file if you use /task or the Hub.)
 ```

 Bottom line:
 - Skills are global capability packs you drop into ~/.omp/agent/skills/ (or a custom directory).
 - Agents inherit that list; you don’t need a separate tab for each skill.
 - Use autoloadSkills (or the Hub’s “Revive/Kill” actions) if you want per‑agent filtering, but the default
   is “all agents can use all discovered skills.”

 If you later want to tidy up, you can rename/remove a SKILL.md, run omp restart, and the change propagates
 instantly.