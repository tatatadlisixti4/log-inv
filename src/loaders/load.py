from .db import get_connection
def load_all():
	with get_connection() as conn:
		""
