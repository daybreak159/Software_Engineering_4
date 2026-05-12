from src.search_engine import search_top_k


def main():
    query = [0.1, 0.2, 0.3]
    candidates = [
        ("cell_001", [0.1, 0.2, 0.4]),
        ("cell_002", [0.8, 0.1, 0.2]),
    ]
    results = search_top_k(query, candidates, k=1)
    print(results)


if __name__ == "__main__":
    main()
