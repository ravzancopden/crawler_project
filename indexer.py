import sqlite3
import urllib.request
import threading
import queue
from parser import LinkExtractor
from database import DB_NAME, init_db

class Indexer:
    def __init__(self, max_threads=5, max_queue_size=10000):
        self.q = queue.Queue(maxsize=max_queue_size)
        self.max_threads = max_threads
        self.active_threads = 0
        self.is_running = False
        self.lock = threading.Lock()
        
    def worker(self):
        conn = sqlite3.connect(DB_NAME, timeout=10)
        while self.is_running:
            try:
                # Block for up to 1 second waiting for an item
                current_url, origin, depth, max_depth = self.q.get(timeout=1)
            except queue.Empty:
                continue

            # Check if visited
            try:
                conn.execute('INSERT INTO visited (url) VALUES (?)', (current_url,))
                conn.commit()
            except sqlite3.IntegrityError:
                self.q.task_done()
                continue # Already visited

            # Fetch and Parse
            try:
                req = urllib.request.Request(current_url, headers={'User-Agent': 'NativeBot/1.0'})
                with urllib.request.urlopen(req, timeout=5) as response:
                    html = response.read().decode('utf-8', errors='ignore')
                    
                extractor = LinkExtractor(current_url)
                extractor.feed(html)
                content = " ".join(extractor.text_content).lower()

                # Save to DB
                conn.execute('''
                    INSERT OR REPLACE INTO pages (url, origin, depth, content) 
                    VALUES (?, ?, ?, ?)
                ''', (current_url, origin, depth, content))
                conn.commit()

                # Add new links to queue if within depth limit
                if depth < max_depth:
                    for link in extractor.links:
                        try:
                            self.q.put_nowait((link, origin, depth + 1, max_depth))
                        except queue.Full:
                            pass # Backpressure triggered: drop link

            except Exception:
                pass # Ignore failed fetches
            finally:
                self.q.task_done()

        conn.close()

    def index(self, origin, k):
        self.is_running = True
        init_db()
        
        self.q.put((origin, origin, 0, k))
        
        self.threads = []
        for _ in range(self.max_threads):
            t = threading.Thread(target=self.worker)
            t.daemon = True
            t.start()
            self.threads.append(t)

    def stop(self):
        self.is_running = False
        for t in self.threads:
            t.join()

    def get_status(self):
        with sqlite3.connect(DB_NAME) as conn:
            indexed_count = conn.execute('SELECT COUNT(*) FROM pages').fetchone()[0]
        return {
            "queue_depth": self.q.qsize(),
            "indexed_pages": indexed_count,
            "is_running": self.is_running
        }