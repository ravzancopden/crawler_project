# Recommendations for Production Deployment

While the current system fulfills the requirements for a single-machine local search engine, deploying this to production at scale would require architectural shifts from monolithic standard-library components to distributed, resilient microservices.

**1. Distributed Queuing and Storage:** The in-memory bounded queue should be replaced by a dedicated message broker like Apache Kafka or RabbitMQ. This provides persistent backpressure and allows horizontal scaling of crawler worker nodes. Additionally, SQLite should be replaced by a distributed NoSQL database (like Cassandra or DynamoDB) for document storage, paired with Elasticsearch or Typesense to handle the actual inverted-index search queries, which would drastically improve relevance ranking over simple SQL `LIKE` queries.

**2. Politeness and Rate Limiting:**
A production crawler must strictly adhere to `robots.txt` and implement dynamic rate limiting per domain. The system should maintain a distributed cache (e.g., Redis) to track the last access time per host, ensuring we do not DDOS target servers. The multi-agent workflow used to build this prototype could be scaled in production as well, using agents for automated anomaly detection, crawler trap identification, and dynamic parsing of complex DOMs.