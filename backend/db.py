import os
import psycopg

from dotenv import load_dotenv
from pgvector.psycopg import register_vector

load_dotenv(override=True)


def get_connection():

    connection = psycopg.connect(
        os.getenv("DATABASE_URL"),
        sslmode="require",
        connect_timeout=10
    )

    register_vector(connection)

    return connection