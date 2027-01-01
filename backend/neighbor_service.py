
from db import get_connection


def get_neighbor_chunks(document_id, chunk_id, window=2):

    query = """
        SELECT
            document_id,
            document_name,
            page_number,
            chunk_id,
            text
        FROM document_chunks
        WHERE document_id = %s
        AND chunk_id BETWEEN %s AND %s
        ORDER BY chunk_id
    """

    with get_connection() as connection:

        with connection.cursor() as cursor:

            cursor.execute(
                query,
                (
                    document_id,
                    max(1, chunk_id - window),
                    chunk_id + window
                )
            )

            rows = cursor.fetchall()

    results = []

    for row in rows:

        results.append({
            "document_id": str(row[0]),
            "document_name": row[1],
            "page_number": row[2],
            "chunk_id": row[3],
            "text": row[4]
        })

    return results



def expand_neighbors(results, window=2):

    expanded_results = {}

    for result in results:

        key = (
            result["document_id"],
            result["chunk_id"]
        )

        expanded_results[key] = result.copy()

    missing_neighbors = []

    for result in results:

        if "neighbor_chunks" not in result:

            missing_neighbors.append(result)

    grouped_neighbors = get_batch_neighbors(
        missing_neighbors,
        window
    )

    for result in results:

        key = (
            result["document_id"],
            result["chunk_id"]
        )

        if "neighbor_chunks" in result:

            neighbors = result["neighbor_chunks"]

        else:

            neighbors = grouped_neighbors.get(
                key,
                []
            )

        for neighbor in neighbors:

            neighbor_key = (
                neighbor["document_id"],
                neighbor["chunk_id"]
            )

            if neighbor_key not in expanded_results:

                new_neighbor = neighbor.copy()

                new_neighbor["is_neighbor"] = True

                expanded_results[neighbor_key] = new_neighbor

    return list(expanded_results.values())


def get_batch_neighbors(results, window=2):

    if not results:

        return {}

    document_ids = []

    chunk_ids = []

    for result in results:

        document_ids.append(
            result["document_id"]
        )

        chunk_ids.append(
            result["chunk_id"]
        )

    query = """
        WITH targets AS (
            SELECT *
            FROM unnest(
                %s::uuid[],
                %s::integer[]
            ) AS t(document_id, target_chunk_id)
        )

        SELECT
            t.target_chunk_id,
            d.document_id,
            d.document_name,
            d.page_number,
            d.chunk_id,
            d.text

        FROM targets t

        JOIN document_chunks d

        ON d.document_id = t.document_id

        AND d.chunk_id BETWEEN
            t.target_chunk_id - %s
            AND t.target_chunk_id + %s

        ORDER BY
            d.document_id,
            t.target_chunk_id,
            d.chunk_id
    """

    with get_connection() as connection:

        with connection.cursor() as cursor:

            cursor.execute(
                query,
                (
                    document_ids,
                    chunk_ids,
                    window,
                    window
                )
            )

            rows = cursor.fetchall()

    grouped_results = {}

    for row in rows:

        key = (
            str(row[1]),
            row[0]
        )

        neighbor = {
            "document_id": str(row[1]),
            "document_name": row[2],
            "page_number": row[3],
            "chunk_id": row[4],
            "text": row[5]
        }

        if key not in grouped_results:

            grouped_results[key] = []

        grouped_results[key].append(neighbor)

    return grouped_results
