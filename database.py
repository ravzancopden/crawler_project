import sqlite3

DB_NAME = "crawler.db"

def init_db():
    # SQLite WAL mode allows concurrent readers and writers
    conn = sqlite3.connect(DB_NAME)
    conn.execute('PRAGMA journal_mode=WAL;')
    
    conn.execute('''
        CREATE TABLE IF NOT EXISTS pages (
            url TEXT PRIMARY KEY,
            origin TEXT,
            depth INTEGER,
            content TEXT
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS visited (
            url TEXT PRIMARY KEY
        )
    ''')
    conn.commit()
    conn.close()