# Lab 4: Tune an ANN Index

*Goes with Lecture 23. Pause the video at "Your turn", work here, then compare.*

A vector search service is too slow and almost too accurate. p95 is 180 ms and the target is 50 ms. Recall@10 is 0.97 and the target is 0.95. Fix it without breaking recall.

## Facts

| Setting | Value |
|---|---|
| Vectors | 20M × 768 dimensions (4 bytes each) |
| HNSW M | 48 |
| ef_construction | 400 |
| ef_search | 500 |
| Memory | 128 GB |
| Peak load | 300 queries a second |

Results of an ef_search sweep:

| ef_search | Recall@10 | p95 |
|---|---|---|
| 500 | 0.970 | 180 ms |
| 200 | 0.966 | 75 ms |
| 100 | 0.958 | 42 ms |
| 64 | 0.941 | 30 ms |

## Your turn

1. What do you build before you touch any setting?
2. Does the index fit in memory? Allow about 400 bytes of graph links per vector.
3. Which setting do you change first, and why that one?
4. Pick a value from the table and defend it.
5. Under real peak load p95 becomes 55 ms. What now?
6. The interviewer asks: "Why does recall drop when users filter by department?"

## Check yourself

- [ ] I measured against exact (brute-force) results
- [ ] I tuned query-time settings before rebuilding the index
- [ ] I tested at peak load, not with single queries
- [ ] I explained why filtering after the search hurts recall

## Model answer

Watch the rest of Lecture 23, or open the worksheet PDF in that lecture's **Resources** on Udemy.
