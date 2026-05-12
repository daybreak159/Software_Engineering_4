def squared_distance(left, right):
    return sum((a - b) ** 2 for a, b in zip(left, right))


def search_top_k(query, candidates, k=3):
    scored = [
        (cell_id, squared_distance(query, vector))
        for cell_id, vector in candidates
    ]
    return sorted(scored, key=lambda item: item[1])[:k]
