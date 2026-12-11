import re

def extract_citation_ids(answer):

    matches = re.findall(
        r"\[Source\s+(\d+)\]",
        answer,
        flags=re.IGNORECASE
    )

    citation_ids = []

    for match in matches:

        source_id = int(match)

        if source_id not in citation_ids:

            citation_ids.append(source_id)

    return citation_ids

def validate_citations(answer, sources):

    citation_ids = extract_citation_ids(answer)

    if not citation_ids:
        return [], False

    validated_sources = []

    for source_id in citation_ids:

        if source_id < 1 or source_id > len(sources):

            return [], False

        source = sources[source_id - 1].copy()

        source["source_id"] = source_id

        validated_sources.append(source)

    return validated_sources, True