# Estimation cheat sheet

Rough numbers are fine in an interview. Say each assumption aloud, round hard, and finish with a sanity check.

## Tokens and cost

- 1 English word is about 1.3 tokens
- Speech is about 140 words a minute
- Monthly cost = requests × (input tokens × input price + output tokens × output price) ÷ 1,000,000
- Always give the cost per request as well as the monthly total
- Prices change. Ask the interviewer, or state the price you assume

## Load

- Average per second = requests a day ÷ 86,400
- Peak = average × a factor you state (2× to 4× is a common assumption)

## Latency

- Total = time to first token + output tokens ÷ tokens per second
- Compare it with the real deadline before you optimize

## Vector storage

- Bytes per vector = dimensions × 4 (float32) or × 1 (int8)
- Storage = vectors × bytes per vector, plus the index links and metadata

## Embedding a corpus

- GPU-days = total tokens ÷ (tokens per second × 86,400)
- Check the rate limits of the source systems. Fetching can be slower than embedding

## GPU memory

- Weights in GB = parameters in billions × 2 (16-bit), × 1 (8-bit) or × 0.5 (4-bit)
- KV cache bytes per token = 2 × layers × KV heads × head size × 2 (at 16-bit)
- Requests that fit = free memory ÷ (tokens per request × KV bytes per token)
- Memory gives the maximum. Your latency target usually allows fewer

## GPU count

1. Requests per second per GPU = concurrent requests ÷ seconds per request
2. GPUs = peak requests per second ÷ that number
3. Add headroom (30% is a reasonable start), round up, then add a spare

## Sanity check

If your estimate doesn't match a number you were given, one assumption is wrong. Say so, and measure instead of guessing.

The [`calculators`](../calculators) folder does all of this in Python.
