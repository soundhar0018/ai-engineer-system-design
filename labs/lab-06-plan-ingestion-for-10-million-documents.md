# Lab 6: Plan Ingestion for 10 Million Documents

*Goes with Lecture 31. Pause the video at "Your turn", work here, then compare.*

A new insurance customer has 10 million documents in shared drives, a wiki, tickets and email. They want to be live in 3 weeks, with updates searchable within 1 hour. Plan the backfill, the update path, the cost and the risks.

## Facts

| Fact | Value |
|---|---|
| Documents | 10M, about 4,000 tokens each |
| Changes | 1% a day |
| Embedding speed | 5,000 tokens a second per GPU |
| Chunk size | about 400 tokens, 768 dimensions |
| Freshness | 1 hour |
| Wiki API limit | 10 requests a second, 2M pages |

Permissions are strict.

## Your turn

1. Work out total tokens, chunks and vector storage.
2. How many GPU-days is the backfill? How many GPUs finish it in 7 days?
3. What might be slower than embedding?
4. Which documents go first?
5. Size the daily update path. Assume only a third of the chunks in a changed document really change.
6. Name the top risks and write a three-week plan.
7. The interviewer says: "Halfway through, you find a chunking bug. Now what?"

## Check yourself

- [ ] I did the corpus math before drawing boxes
- [ ] I checked source rate limits, not only GPUs
- [ ] I ordered documents by value
- [ ] I can re-run without fetching everything again

## Model answer

Watch the rest of Lecture 31, or open the worksheet PDF in that lecture's **Resources** on Udemy.
