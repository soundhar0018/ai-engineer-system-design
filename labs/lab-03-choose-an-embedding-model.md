# Lab 3: Choose an Embedding Model

*Goes with Lecture 22. Pause the video at "Your turn", work here, then compare.*

A manufacturer with sites in India, Germany and Brazil wants search over its documents. The interviewer asks: "Which embedding model will you use, and why?" Decide with data.

## Facts

- 2M chunks of 350 tokens, 200,000 queries a day
- Documents in English, German, Portuguese and Hindi; queries mix languages
- Retrieval p95 under 200 ms
- Data must stay in the customer's region
- Assume 4 bytes per dimension, $0.10 per 1M embedding tokens and 20 tokens per query

| Model | Type | Dimensions |
|---|---|---|
| A | API, multilingual | 1,536 |
| B | Open, multilingual | 1,024 |
| C | Open, English, small and fast | 384 |

Recall@10 on a 200,000-chunk sample:

| Language | A | B | C |
|---|---|---|---|
| English | .91 | .89 | .88 |
| German | .88 | .87 | – |
| Portuguese | .87 | .86 | – |
| Hindi | .82 | .83 | .41 |
| Cross-language | .84 | .82 | .35 |

## Your turn

1. What should the test set look like before you trust any score?
2. Which model do the results rule out, and why?
3. Work out vector storage for A and B, the cost to embed the corpus with A, and A's daily query cost.
4. Which requirement decides between the last two?
5. The interviewer says: "What if A scored 5 points higher?"

## Check yourself

- [ ] My test set matched real usage, including mixed-language queries
- [ ] I did not choose on the English score alone
- [ ] I calculated storage and cost
- [ ] I treated data residency as a hard constraint, not a preference

## Model answer

Watch the rest of Lecture 22, or open the worksheet PDF in that lecture's **Resources** on Udemy.
