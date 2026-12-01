# Cryptocurrency Market Data ELT Pipeline

An automated ELT (Extract, Load, Transform) data pipeline that collects cryptocurrency market data from the CoinGecko API, stores raw data in PostgreSQL, and transforms it into structured analytical datasets using dbt. Apache Airflow orchestrates the pipeline through scheduled workflows, while Docker Compose provides a containerized development environment.

## Architecture

The pipeline follows an ELT architecture, separating data ingestion from transformation.

```text
              CoinGecko API
                    |
                    v
             Python Ingestion
                    |
                    v
                PostgreSQL
                (Raw Data)
                    |
                    v
                   dbt
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Staging  Intermediate  Marts
          |         |         |
          +---------+---------+
                    |
                    v
          Analytical Datasets


          Apache Airflow
          (Workflow Orchestration)

          Docker Compose
          (Infrastructure)
```

## Technologies

| Technology | Purpose |
|---|---|
| Python | API data extraction and ingestion |
| CoinGecko API | Cryptocurrency market data source |
| PostgreSQL | Relational database and data storage |
| psycopg2 | Python connectivity to PostgreSQL |
| dbt | SQL-based data transformation and modeling |
| Apache Airflow | Workflow orchestration and scheduling |
| Docker | Containerization |
| Docker Compose | Multi-container infrastructure management |
| WSL Ubuntu | Linux development environment |

## Pipeline Workflow

### 1. Data Extraction

Python scripts retrieve cryptocurrency market data from the CoinGecko API through HTTP requests.

The extracted data is prepared for ingestion into the PostgreSQL database.

### 2. Data Loading

The extracted data is inserted into PostgreSQL using the `psycopg2` library.

PostgreSQL serves as the central storage layer, maintaining the ingested data before transformation.

### 3. Data Transformation with dbt

dbt is used to transform raw data into structured analytical datasets through a layered modeling approach.

The project follows three modeling layers:

- **Staging:** Initial data preparation, cleaning, and standardization.
- **Intermediate:** Reusable transformation logic and intermediate data models.
- **Marts:** Final analytical models designed for downstream consumption.

This structure improves modularity, maintainability, and separation of transformation logic.

### 4. Workflow Orchestration with Airflow

Apache Airflow automates the execution of the pipeline through scheduled DAGs.

The workflow coordinates the ingestion and transformation stages, ensuring that data extraction and dbt transformations execute according to their dependencies.

### 5. Containerized Infrastructure

Docker Compose manages the project's services and provides an isolated development environment.

The infrastructure runs within Docker containers on Windows 11 using WSL and Ubuntu.

## Project Structure

```text
airflow-pipeline/
│
├── dags/
│   └── ...
│
├── scripts/
│   └── ...
│
├── dbt/
│   └── ...
│
├── docker-compose.yml
│
└── README.md
```

The directory structure above illustrates the main logical components. Adapt the filenames and directories to match the actual repository.

## Getting Started

### Prerequisites

- Docker Desktop
- WSL 2
- Ubuntu Linux
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/Ayoech/stocks_data_pipeline.git

cd stocks_data_pipeline
```

Start the containerized infrastructure:

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

To stop the infrastructure:

```bash
docker compose down
```

Refer to the Docker Compose configuration and service-specific configurations for the complete environment setup.

## Key Engineering Concepts

This project demonstrates practical implementation of:

- ELT pipeline architecture.
- REST API data ingestion using Python.
- Relational data storage with PostgreSQL.
- SQL transformations and modular data modeling with dbt.
- Dependency management and scheduled workflows with Apache Airflow.
- Containerized infrastructure using Docker Compose.
- Separation of raw, intermediate, and analytical data layers.

## Author

**Ayoub Echaib**

- GitHub: [Ayoech](https://github.com/Ayoech)
- LinkedIn: [ayoub-echaib](https://www.linkedin.com/in/ayoub-echaib)
