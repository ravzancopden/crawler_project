import sys
from database import init_db
from indexer import Indexer
from search import search_query

def run_cli():
    indexer = Indexer()
    
    print("=== Multi-Agent Search Engine CLI ===")
    print("Commands:")
    print("  index <url> <depth>   - Start indexing")
    print("  search <query>        - Search indexed pages")
    print("  status                - View crawler status")
    print("  exit                  - Stop and exit")
    
    while True:
        try:
            cmd_input = input("\n> ").strip().split(" ", 2)
            if not cmd_input or cmd_input[0] == "":
                continue
                
            cmd = cmd_input[0].lower()
            
            if cmd == "index":
                if len(cmd_input) < 3:
                    print("Usage: index <url> <depth>")
                    continue
                url = cmd_input[1]
                try:
                    k = int(cmd_input[2])
                    indexer.index(url, k)
                    print(f"Started indexing {url} to depth {k} in background.")
                except ValueError:
                    print("Depth must be an integer.")
                    
            elif cmd == "search":
                if len(cmd_input) < 2:
                    print("Usage: search <query>")
                    continue
                query = " ".join(cmd_input[1:])
                results = search_query(query)
                print(f"\nFound {len(results)} results:")
                for r in results:
                    print(f" - URL: {r[0]} | Origin: {r[1]} | Depth: {r[2]}")
                    
            elif cmd == "status":
                status = indexer.get_status()
                print(f"Status: {'Running' if status['is_running'] else 'Idle'}")
                print(f"Queue Depth: {status['queue_depth']}")
                print(f"Indexed Pages: {status['indexed_pages']}")
                
            elif cmd == "exit":
                print("Stopping threads and exiting...")
                indexer.stop()
                sys.exit(0)
            else:
                print("Unknown command.")
                
        except KeyboardInterrupt:
            indexer.stop()
            sys.exit(0)

if __name__ == "__main__":
    init_db()
    run_cli()