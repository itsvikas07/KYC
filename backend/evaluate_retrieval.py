
import json
import time

from rerank_service import rerank_search
from advanced_service import advanced_search


def calculate_metrics(results, relevant_chunks, k):

    retrieved = []

    for result in results[:k]:

        retrieved.append((
            result["document_name"],
            result["chunk_id"]
        ))

    relevant = set()

    for chunk in relevant_chunks:

        relevant.add((
            chunk["document_name"],
            chunk["chunk_id"]
        ))

    correct = set(retrieved).intersection(relevant)

    precision = len(correct) / k

    recall = (
        len(correct) / len(relevant)
        if relevant else 0
    )

    hit = 1 if correct else 0

    reciprocal_rank = 0

    for rank, chunk in enumerate(
        retrieved,
        start=1
    ):

        if chunk in relevant:

            reciprocal_rank = 1 / rank

            break

    return {
        "precision": precision,
        "recall": recall,
        "hit": hit,
        "reciprocal_rank": reciprocal_rank
    }


def evaluate_pipeline(search_function, dataset, name, k=5):

    total_precision = 0

    total_recall = 0

    total_hits = 0

    total_rr = 0

    total_time = 0

    count = len(dataset)

    print("\nEvaluating:", name)

    for item in dataset:

        question = item["question"]

        start = time.perf_counter()

        results = search_function(
            question,
            top_k=k
        )

        elapsed = time.perf_counter() - start

        metrics = calculate_metrics(
            results,
            item["relevant_chunks"],
            k
        )

        total_precision += metrics["precision"]

        total_recall += metrics["recall"]

        total_hits += metrics["hit"]

        total_rr += metrics["reciprocal_rank"]

        total_time += elapsed

        print("\nQuestion:", question)

        print("Metrics:", metrics)

        print("Time:", round(elapsed, 3))

    summary = {
        "pipeline": name,
        "precision": total_precision / count,
        "recall": total_recall / count,
        "hit_rate": total_hits / count,
        "mrr": total_rr / count,
        "average_time": total_time / count
    }

    return summary


with open(
    "evaluation_dataset.json",
    "r",
    encoding="utf-8"
) as file:

    dataset = json.load(file)


if not dataset:

    raise ValueError("Evaluation dataset is empty")


baseline = evaluate_pipeline(
    rerank_search,
    dataset,
    "Baseline RAG"
)


advanced = evaluate_pipeline(
    advanced_search,
    dataset,
    "Advanced RAG"
)


print("\n===== FINAL COMPARISON =====")

for result in [baseline, advanced]:

    print("\nPipeline:", result["pipeline"])

    print(
        "Precision@5:",
        round(result["precision"], 4)
    )

    print(
        "Recall@5:",
        round(result["recall"], 4)
    )

    print(
        "Hit Rate@5:",
        round(result["hit_rate"], 4)
    )

    print("MRR:", round(result["mrr"], 4))

    print(
        "Average latency:",
        round(result["average_time"], 3)
    )
