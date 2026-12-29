# Lab 11: Plan GPU Capacity

*Goes with Lecture 52. Pause the video at "Your turn", work here, then compare.*

A hospital wants an assistant that turns dictated clinical notes into structured summaries. Everything runs on its own hardware. The budget holder asks one question: "How many GPUs?"

## Facts

| Fact | Value |
|---|---|
| Clinicians | 5,000, 12 summaries each per shift |
| Daytime share | 80% of the load in a 10-hour window |
| Peak hour | 2× the daytime average |
| Tokens | 3,000 in, 500 out |
| Model | 30B, fine-tuned (48 layers, 8 KV heads of size 128) |
| Target | p95 under 15 seconds |
| GPU | 80 GB memory |

Load test on one GPU:

| Concurrent requests | Tokens/s per request | Total time |
|---|---|---|
| 30 | 25 | about 20 s |
| 16 | 40 | about 13.5 s |

## Your turn

1. How much memory do the weights take at 16-bit and 8-bit? What is left?
2. How much KV cache does one request need? How many fit?
3. What is the peak load in requests a second?
4. Which concurrency do you allow, and how many requests a second does one GPU serve?
5. How many GPUs? Include headroom and redundancy.
6. The interviewer says: "Run 50 at once to save hardware."

## Check yourself

- [ ] I counted KV cache, not only weights
- [ ] I sized for the peak hour, not the average
- [ ] I let latency, not memory, set the concurrency
- [ ] I added headroom and a spare

## Model answer

Watch the rest of Lecture 52, or open the worksheet PDF in that lecture's **Resources** on Udemy.
