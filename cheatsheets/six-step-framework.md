# The 6-step design framework

For a 45-minute AI system design round. Goes with Lecture 68.

| Step | Time | What you do |
|---|---|---|
| 1. Clarify | 5 min | Users and top tasks. Does it answer or act? What data? What is out of scope? |
| 2. Estimate | 5 min | Requests a day and at peak, tokens per request, cost, corpus size, chunks, storage |
| 3. Design | 10 min | Draw the end-to-end flow, online and offline |
| 4. Deep dive | 15 min | The most important or riskiest part: options → trade-offs → choice → numbers |
| 5. Evaluate | 5 min | Offline: golden set, metrics, judges. Online: A/B test and guardrails |
| 6. Risks and wrap | 5 min | Hallucination, injection, leakage, cost blowups, drift. Then a 30-second summary |

## Boxes to consider in step 3

- **Online:** client, API and auth, orchestrator, retrieval and tools, model gateway, guardrails, logging
- **Offline:** ingestion, evaluation, feedback

## Say this at the start

"I'll clarify the requirements, do quick estimates, draw the design, go deep on the riskiest part, then cover evaluation and risks. Is there an area you want me to focus on?"

## When the requirements change midway

1. Repeat the new requirement in your own words
2. Name the parts of the design it affects
3. Update only those parts. For example, "it must work offline" means you revisit hosting

## Four common mistakes

- [ ] Skipping clarification
- [ ] No numbers
- [ ] Going deep too early
- [ ] No time left for evaluation and risks

## Steps and scoring

| Interviewer scores | Shown in step |
|---|---|
| Requirements | 1 |
| Cost and scale | 2 |
| Architecture | 3 |
| Model and data choices | 4 |
| Evaluation | 5 |
| Safety | 6 |
| Communication | Every step |
