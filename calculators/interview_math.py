"""Back-of-the-envelope math for AI system design interviews.

Standard library only. Run it to see examples:  python calculators/interview_math.py
All prices and speeds are inputs. Nothing here is a real vendor price.
"""
from collections import Counter
from math import ceil
from statistics import NormalDist

DAY = 86_400


def llm_cost(requests, tokens_in, tokens_out, price_in, price_out):
    """Total cost. Prices are per 1M tokens."""
    return requests * (tokens_in * price_in + tokens_out * price_out) / 1e6


def latency_seconds(first_token_s, tokens_out, tokens_per_s):
    """Time to generate a whole answer."""
    return first_token_s + tokens_out / tokens_per_s


def vector_storage_gb(vectors, dimensions, bytes_per_dim=4):
    """Raw vector storage in GB (1 GB = 1e9 bytes), without index links."""
    return vectors * dimensions * bytes_per_dim / 1e9


def embedding_gpu_days(total_tokens, tokens_per_s):
    """GPU-days needed to embed a corpus."""
    return total_tokens / (tokens_per_s * DAY)


def kv_bytes_per_token(layers, kv_heads, head_dim, bytes_per_value=2):
    """KV cache for one token. The leading 2 is one key plus one value."""
    return 2 * layers * kv_heads * head_dim * bytes_per_value


def max_concurrent(free_gb, tokens_per_request, kv_bytes):
    """Requests that fit in GPU memory. Latency may allow fewer."""
    return int(free_gb * 1e9 // (tokens_per_request * kv_bytes))


def gpus_needed(peak_rps, concurrent, seconds_per_request, headroom=0.3, spares=1):
    """GPUs for the peak, with headroom, rounded up, plus spares."""
    rps_per_gpu = concurrent / seconds_per_request
    return ceil(peak_rps / rps_per_gpu * (1 + headroom)) + spares


def non_inferiority_n(base_rate, margin, alpha=0.05, power=0.8):
    """Approximate users per group for a one-sided non-inferiority test on a rate."""
    z = NormalDist().inv_cdf
    return ceil(2 * base_rate * (1 - base_rate) * (z(1 - alpha) + z(power)) ** 2 / margin**2)


def cohens_kappa(labels_a, labels_b):
    """Agreement between two raters, corrected for chance. 1 is perfect, 0 is chance."""
    if not labels_a or len(labels_a) != len(labels_b):
        raise ValueError("Both raters need the same number of labels, at least one.")
    n = len(labels_a)
    observed = sum(a == b for a, b in zip(labels_a, labels_b)) / n
    a, b = Counter(labels_a), Counter(labels_b)
    expected = sum(a[k] * b[k] for k in a) / n**2
    return 1.0 if expected == 1 else (observed - expected) / (1 - expected)


if __name__ == "__main__":
    print("Example numbers only. Change them to match your question.\n")
    cost = llm_cost(300_000, 2_000, 300, price_in=1, price_out=4)
    print(f"300k requests, 2,000 in / 300 out:  ${cost:,.0f} a month")
    print(f"Answer time (0.5 s + 300 tokens at 60/s):  {latency_seconds(0.5, 300, 60):.1f} s")
    print(f"5M vectors of 1,024 dimensions:  {vector_storage_gb(5e6, 1024):.1f} GB")
    print(f"Embed 2B tokens at 4,000/s:  {embedding_gpu_days(2e9, 4_000):.1f} GPU-days")
    kv = kv_bytes_per_token(layers=32, kv_heads=8, head_dim=128)
    print(f"KV cache (32 layers, 8 heads of 128):  {kv / 1000:.0f} KB a token")
    print(f"Requests of 2,300 tokens in 10 GB:  {max_concurrent(10, 2_300, kv)}")
    print(f"GPUs for 5 requests/s (12 at once, 8 s each):  {gpus_needed(5, 12, 8)}")
    print(f"Users per group (70% base, 2-point margin):  {non_inferiority_n(0.70, 0.02):,}")
