def recall_at_k(expected_ids, result_ids, k):
    expected = set(expected_ids[:k])
    actual = set(result_ids[:k])
    if not expected:
        return 0.0
    return len(expected & actual) / len(expected)
