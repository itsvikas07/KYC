
from neighbor_service import get_batch_neighbors
from neighbor_service import get_neighbor_chunks


def enrich_chunk(result, window=2, neighbors=None):

    enriched = result.copy()

    if neighbors is None:

        neighbors = get_neighbor_chunks(
            result["document_id"],
            result["chunk_id"],
            window
        )

    previous_text = []

    following_text = []

    for neighbor in neighbors:

        if neighbor["chunk_id"] < result["chunk_id"]:

            previous_text.append(
                neighbor["text"]
            )

        elif neighbor["chunk_id"] > result["chunk_id"]:

            following_text.append(
                neighbor["text"]
            )

    previous_context = " ".join(previous_text)

    following_context = " ".join(following_text)

    previous_words = previous_context.split()

    following_words = following_context.split()

    previous_context = " ".join(
        previous_words[-180:]
    )

    following_context = " ".join(
        following_words[:60]
    )

    enriched["rerank_text"] = (
        f"Target passage:\n{result['text']}\n\n"
        f"Previous context:\n{previous_context}\n\n"
        f"Following context:\n{following_context}"
    )

    enriched["neighbor_chunks"] = neighbors

    return enriched


def enrich_results(results, window=2):

    grouped_neighbors = get_batch_neighbors(
        results,
        window
    )

    enriched_results = []

    for result in results:

        key = (
            result["document_id"],
            result["chunk_id"]
        )

        neighbors = grouped_neighbors.get(
            key,
            []
        )

        enriched = enrich_chunk(
            result,
            window,
            neighbors
        )

        enriched_results.append(enriched)

    return enriched_results
