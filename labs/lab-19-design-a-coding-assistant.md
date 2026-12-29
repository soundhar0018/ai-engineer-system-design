# Lab 19: Design a Coding Assistant

*Goes with Lecture 76. Pause the video at "Your turn", work here, then compare.*

**Timed mock, 45 minutes.** "Design an AI agent that fixes failing tests and opens pull requests." It edits and runs code, so sandboxing, evaluation and trust matter.

## Facts

| Question | Answer |
|---|---|
| Company | 800 engineers, one large monorepo |
| Tickets | About 200 failing or flaky tests a week |
| Permissions | Opens pull requests, never merges |
| Review | An engineer reviews every pull request |
| Hosting | Code stays in the company's cloud |

## Your turn

1. **Clarify and estimate (10 min).** Assume 30 steps a ticket, 20,000 tokens a step and $3 per 1M tokens.
2. **Design (10 min).** What may the sandbox reach? Which tools does the agent get?
3. **Deep dive (15 min).** The agent makes a test pass by weakening it. How do you stop that?
4. **Evaluate and risks (10 min).** How do you test the agent before anyone trusts it?

## Check yourself

- [ ] Sandboxed execution
- [ ] People control merging
- [ ] A guard against weakened tests
- [ ] A replay benchmark built from real history

## Model answer

Watch the rest of Lecture 76, or open the worksheet PDF in that lecture's **Resources** on Udemy.
