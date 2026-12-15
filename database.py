import sqlite3

def init_db():
    conn = sqlite3.connect("payments.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS requests (
            request_id TEXT PRIMARY KEY
        )
    """)
    conn.commit()
    conn.close()

def request_already_used(request_id):
    conn = sqlite3.connect("payments.db")

    try:
        conn.execute(
            "INSERT INTO requests (request_id) VALUES (?)",
            (request_id,)
        )
        conn.commit()
        return False
    except sqlite3.IntegrityError:
        return True
    finally:
        conn.close()