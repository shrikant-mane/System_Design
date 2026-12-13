
# System Design

A practical learning repository dedicated to understanding System Design concepts, distributed systems, scalable architectures, and their real-world implementations using Python.

This repository documents my System Design learning journey through theoretical concepts, technical notes, practical implementations, comparisons, and hands-on projects.

## 🎯 Objectives

- Understand the fundamentals of System Design.
- Learn how scalable and distributed systems work.
- Explore High-Level Design (HLD) and Low-Level Design (LLD).
- Understand architectural patterns and their trade-offs.
- Implement System Design concepts using Python.
- Build practical applications using FastAPI, PostgreSQL, and Redis.
- Develop problem-solving and system design interview skills.

## 📚 Topics Covered

### 1. System Design Fundamentals
- What is System Design?
- High-Level Design (HLD) vs Low-Level Design (LLD)
- Scalability
- Vertical vs Horizontal Scaling
- Latency vs Throughput
- Availability and Reliability
- Fault Tolerance
- Performance and Bottlenecks

### 2. Load Balancing
- What is Load Balancing?
- Layer 4 vs Layer 7 Load Balancing
- Reverse Proxy
- Load Balancing Algorithms
  - Round Robin
  - Weighted Round Robin
  - Least Connections
  - IP Hash
- Health Checks
- Sticky Sessions
- TLS Termination
- Failover and High Availability

**Practical Implementation:**
- Build a Load Balancer using Python.
- Distribute requests across multiple FastAPI instances.
- Implement health checks and request distribution.

### 3. Caching Systems
- What is Caching?
- Local vs Distributed Caching
- Redis Fundamentals
- Cache-Aside
- Read-Through
- Write-Through
- Write-Back
- Write-Around
- Cache Invalidation
- TTL (Time To Live)
- Cache Eviction Policies
  - LRU (Least Recently Used)
  - LFU (Least Frequently Used)
  - FIFO (First In First Out)
- Cache Stampede
- Cache Penetration
- Cache Avalanche
- Hot Keys
- Cache Consistency

**Practical Implementation:**
- Build a FastAPI + PostgreSQL + Redis application.
- Compare API latency with and without caching.
- Implement cache invalidation and expiration.

### 4. Distributed Systems
- Distributed System Fundamentals
- CAP Theorem
- Consistency and Availability
- Partition Tolerance
- Strong vs Eventual Consistency
- Replication
- Sharding
- Data Partitioning
- Fault Tolerance

### 5. Database Design
- SQL vs NoSQL
- Relational Database Concepts
- Database Indexing
- Database Normalization
- Replication
- Sharding
- Connection Pooling
- Query Optimization

### 6. Architecture & Design Patterns
- Monolithic Architecture
- Microservices Architecture
- Event-Driven Architecture
- Client-Server Architecture
- API Gateway
- Reverse Proxy
- Message Queues
- Design Patterns

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Implementation |
| FastAPI | Backend Development |
| PostgreSQL | Relational Database |
| Redis | Caching |
| Git & GitHub | Version Control |
| Docker | Containerization |

## 💻 Practical Projects

This repository focuses on implementing concepts rather than only learning theory.

Some of the hands-on implementations include:

1. Python-based Load Balancer
2. Multiple FastAPI Server Instances
3. Redis Caching Implementation
4. Cache Eviction Policies
5. Cache Invalidation
6. API Performance Comparison
7. FastAPI + PostgreSQL + Redis Integration

## 📖 Learning Approach

Each topic is explored through the following approach:

1. **Understand:** Learn the concept and its fundamentals.
2. **Explore:** Understand architecture, components, and working mechanisms.
3. **Compare:** Study different approaches, algorithms, and trade-offs.
4. **Implement:** Build practical examples using Python.
5. **Analyze:** Evaluate performance, scalability, and limitations.

## 🎯 Goal

The ultimate goal of this repository is to develop a strong understanding of System Design and gain practical experience in designing, building, and scaling reliable software systems.

---

**Learning by Understanding | Building by Implementing | Improving by Analyzing**
