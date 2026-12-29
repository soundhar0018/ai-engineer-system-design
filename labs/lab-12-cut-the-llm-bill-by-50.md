# Lab 12: Cut the LLM Bill by 50%

*Goes with Lecture 53. Pause the video at "Your turn", work here, then compare.*

Nova Search costs $120,000 a month. Leadership wants $60,000 by next quarter without hurting quality. Break the bill down, find the levers and plan the order.

## Facts

10M queries a month, with three calls per query:

| Call | Input tokens | Output tokens |
|---|---|---|
| Rewrite the query | 1,000 | 50 |
| Answer | 8,000 | 400 |
| Verify the answer | 3,000 | 20 |

Assume $3 per 1M input tokens and $12 per 1M output tokens.

Spend measured from the logs: rewrite $18,000, answer $78,000, verify $24,000.

## Your turn

1. Estimate the cost of the rewrite call and of the answer call's input. Compare with the real bill.
2. The numbers don't match. What might explain it, and what do you do?
3. List six levers. Estimate the saving from each.
4. Draw the waterfall from $120,000. Does it reach the target?
5. How do you protect quality?
6. The interviewer asks: "Which lever is riskiest?"

## Check yourself

- [ ] I noticed that the estimate did not match the bill
- [ ] I used measured spend per call type
- [ ] I tested every lever against the golden set
- [ ] I shipped the safest changes first

## Model answer

Watch the rest of Lecture 53, or open the worksheet PDF in that lecture's **Resources** on Udemy.
