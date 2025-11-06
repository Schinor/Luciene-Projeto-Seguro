import sqlite3
from .connection import get_db_connection

def init_db():
    conn = get_db_connection()
    with open('api/database/schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
