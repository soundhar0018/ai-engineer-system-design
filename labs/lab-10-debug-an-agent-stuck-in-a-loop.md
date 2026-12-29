# Lab 10: Debug an Agent Stuck in a Loop

*Goes with Lecture 46. Pause the video at "Your turn", work here, then compare.*

A research agent was asked to "summarize this quarter's support trends". It hit its 30-step limit and never finished. Read the trace, find the causes and fix them.

## Facts

```
1  query_tickets(start=Q1)   -> error: result too large
2  query_tickets(start=Q1)   -> error: result too large
3  query_tickets(limit=50)   -> 50 rows (6k tokens)
4  query_tickets(limit=50)   -> the same 50 rows
5..30  small variations       -> repeats
```
- The system prompt says: "Be thorough"
- The whole context is sent again at every step

## Your turn

1. What is wrong with the tool?
2. What is wrong with the prompt?
3. Which runtime controls are missing?
4. Estimate the wasted tokens by step 15.
5. Write a fix plan and the trajectory you expect afterwards.
6. The interviewer asks: "Why not just raise the step limit?"

## Check yourself

- [ ] I found causes in all three layers: tool, prompt, controls
- [ ] I saw that no new information arrived after step 3
- [ ] I estimated the cost of the failure
- [ ] I added a regression test for this scenario

## Model answer

Watch the rest of Lecture 46, or open the worksheet PDF in that lecture's **Resources** on Udemy.
