import sqlite3
from database import DB_NAME

def search_query(query):
    conn = sqlite3.connect(DB_NAME)
    query = query.lower()
    
    # Simple relevancy: check if the query string is in the text content
    cursor = conn.execute('''
        SELECT url, origin, depth 
        FROM pages 
        WHERE content LIKE ?
    ''', (f'%{query}%',))
    
    results = cursor.fetchall()
    conn.close()
    return results