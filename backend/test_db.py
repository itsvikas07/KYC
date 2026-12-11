from db import get_connection

with get_connection() as connection:

    with connection.cursor() as cursor:

        cursor.execute("SELECT NOW()")

        result = cursor.fetchone()

        print("Database connected successfully")

        print(result)