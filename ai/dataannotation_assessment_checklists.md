# DataAnnotation Assessment Checklists

## 1. While Answering Questions
- [ ] **Do not paste large chunks of text into response boxes.** Type your answers natively in the text area so your keystroke cadence matches your word count. *(Note: Pasting a short URL, exact number, or brief source quote for fact-checking is fine.)*
- [ ] **Copy from DA's page freely for research.** Highlighting and copying prompt claims to verify them in Google is standard workflow.
- [ ] **Set up a side-by-side window for research.** Put your browser windows side-by-side so you can read search results without losing focus (`blur`) on the assessment window.
- [ ] **Use your own natural voice, not "AI voice."** Avoid formulaic chatbot transitions (*"In conclusion,"* *"It is important to note"*), unprompted bullet lists, and generic filler. Be direct, specific, and conversational.
- [ ] **Follow every constraint in the prompt.** Many assessment prompts include subtle negative constraints (e.g., *"do not use the letter 'e'"* or *"limit to two sentences"*). Read the prompt twice before submitting.
- [ ] **Take your time and read carefully.** Rushing through tasks—especially reading complex instructions in 5 seconds—is a major red flag for automated quality filters.
- [ ] **If monitoring telemetry, open and undock DevTools before loading DA's URL.** Opening DevTools mid-session triggers window `resize` events that some anti-cheat scripts look for.

## 2. While Monitoring DA's Capture Habits via DevTools
- [ ] **Elements tab**
  - [ ] Select `document` or `<body>` (and later, inspect a specific `<textarea>` box) and open the **Event Listeners** sub-pane on the right.
  - [ ] Check for listeners under `copy`, `paste`, `cut`, `selectionchange`, `keydown`, `keyup`, `visibilitychange`, and `blur`.
  - [ ] Expand any listener found to see whether it points to DA's own bundle (`app.js`) or a third-party analytics script.
- [ ] **Network tab**
  - [ ] Check **"Preserve log"** at the top of the Network tab so requests don't disappear if the page reloads or navigates upon submission.
  - [ ] Filter by **Fetch/XHR** to watch standard API calls, and check the **WS** filter to see if any persistent WebSocket connections are streaming live events.
  - [ ] Watch for outgoing requests not just immediately after `Ctrl+C`, but also **while typing** and **right when you click Submit** (when batched telemetry queues flush).
  - [ ] Look for requests to third-party analytics or session-replay domains (e.g., Datadog, Sentry, Segment, FullStory, PostHog) and inspect their **Payload** tab to see what JSON fields are transmitted.
- [ ] **Application tab**
  - [ ] Check **Local Storage** and **Session Storage** to see if scripts are buffering keystroke counts, timestamps, or event arrays locally before sending them to the server.
- [ ] **Console tab**
  - [ ] Check for any verbose logs, warnings, or errors mentioning analytics, telemetry, or blocked tracking scripts. *(Note: Production sites usually strip out `console.log` statements, so an empty console doesn't mean nothing is running.)*

## 3. While Writing & Justifying Responses
- [ ] **Address every single constraint—especially negative ones.** Assessment prompts often hide tricky rules inside normal-sounding requests (e.g., *"write a summary without using passive voice,"* *"include 3 examples but no bullet points,"* or *"only use information provided in the text"*). Checklist every constraint before hitting submit.
- [ ] **Cite specific evidence from the prompt or outputs.** Instead of writing vague praise like *"Model A is better because it is more helpful and accurate,"* point to exact details: *"Model A correctly caught that the user asked for a nut-free recipe, whereas Model B included almond flour in step 2."*
- [ ] **Verify factual claims, dates, and math—don't assume.** AI models frequently sound confident while hallucinating numbers, citations, or basic arithmetic. Always run calculations yourself and double-check dates, names, and links via search.
- [ ] **Check for subtle hallucinations in "helpful" extra details.** Even when a model answers the core question right, it may invent a fake quote, misattribute a law, or add an unsupported caveat at the end. Flagging those hidden errors shows high attention to detail.
- [ ] **Match the requested tone and format.** If a prompt asks for a casual text message, a terse JSON object, or a 3-sentence explanation, judge whether the AI actually respected that format rather than defaulting to a long essay with bullet points.
- [ ] **State your reasoning clearly and concisely.** Human graders read hundreds of rationales. Get straight to the point—explain *which* option won, *why* (backed by specific examples), and whether the losing model had any critical safety or instruction-following failures.
- [ ] **Watch out for sycophancy and false premises.** If a user prompt contains a false premise (e.g., *"Why did Abraham Lincoln invent the telephone?"*), a good AI response should politely correct the premise rather than playing along.
