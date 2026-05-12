from src.search_engine import search_top_k


def test_search_top_k_returns_nearest_cell():
    query = [0.0, 0.0]
    candidates = [
        ("far", [10.0, 10.0]),
        ("near", [0.1, 0.1]),
    ]
    assert search_top_k(query, candidates, k=1)[0][0] == "near"
