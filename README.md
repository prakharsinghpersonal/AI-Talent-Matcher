# AI Talent Matching Engine

## Overview
A next-generation backend matching engine built with **Python** and **Go** to automate recruiting workflows. It intelligently pairs candidates to relevant roles and manages contracting data via secure REST APIs.

## Highlights
- **Intelligent Matching**: Python-based algorithms to score and rank candidate profiles against job descriptions.
- **High-Performance API**: Go-based REST API for handling transactional data and contracting workflows with 99.9% reliability.
- **Scalability**: Designed to process 5,000+ candidate profiles efficiently.
- **SQL Integration**: rRobust relational schema for data management.

## Tech Stack
- **Matching Engine**: Python
- **API Server**: Go (Golang)
- **Database**: SQL

## Usage
### Start API Server
```bash
go run src/api/server.go
```

### Run Matching Job
```bash
python src/matcher.py --job_id 123
```
