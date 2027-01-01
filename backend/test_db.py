from db import get_connection

try:

    print("Connecting to Supabase...")

    with get_connection() as connection:

        print("Database connected successfully")

        with connection.cursor() as cursor:

            cursor.execute(
                "SELECT COUNT(*) FROM document_chunks"
            )

            result = cursor.fetchone()

            print("Total chunks:", result[0])

except Exception as e:

    print("Database connection failed:")

    print(e)