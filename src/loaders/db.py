import os
import psycopg
from contextlib import contextmanager

@contextmanager
def get_connection():
	conn = psycopg.connect(
		host=os.getenv("HOST"),
        dbname=os.getenv("DBNAME"),
        user=os.getenv("USER"),
        password=os.getenv("PASSWORD")
	)
	try:
		yield conn
		conn.commit()
	except Exception:
		conn.rollback()
		raise
	finally:
		conn.close()
