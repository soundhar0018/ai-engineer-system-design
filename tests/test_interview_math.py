import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "calculators"))
import interview_math as m


def test_cost_and_latency():
    assert m.llm_cost(1_000_000, 1_000, 100, 1, 4) == pytest.approx(1_400)
    assert m.latency_seconds(1, 100, 50) == 3


def test_storage_and_embedding():
    assert m.vector_storage_gb(1e6, 1_000) == pytest.approx(4)
    assert m.vector_storage_gb(1e6, 1_000, bytes_per_dim=1) == pytest.approx(1)
    assert m.embedding_gpu_days(86_400_000, 1_000) == pytest.approx(1)


def test_gpu_math():
    assert m.kv_bytes_per_token(1, 1, 1) == 4
    assert m.max_concurrent(1, 1_000, 100_000) == 10
    assert m.gpus_needed(10, 10, 1, headroom=0, spares=0) == 1
    assert m.gpus_needed(10, 10, 1) == 3


def test_smaller_margin_needs_more_users():
    assert m.non_inferiority_n(0.5, 0.01) > m.non_inferiority_n(0.5, 0.02)


def test_kappa():
    assert m.cohens_kappa(["p", "f"], ["p", "f"]) == 1
    assert m.cohens_kappa(["p", "p", "f", "f"], ["p", "f", "p", "f"]) == 0
    with pytest.raises(ValueError):
        m.cohens_kappa([], [])
