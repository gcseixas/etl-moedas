from contextlib import contextmanager
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

conexao = os.getenv("CONNECTION_STRING")

@contextmanager
def get_db():
    conn = psycopg2.connect(
        conexao
    )
    cur = conn.cursor()

    try:
        yield cur  

        conn.commit()

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        cur.close()
        conn.close()
        
