from query_service import expand_query

question = input("Enter your question: ")

queries = expand_query(question)

print("\n===== SEARCH QUERIES =====")

for i in range(len(queries)):

    print(i + 1, queries[i])