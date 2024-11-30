
# ETL Framework

A modern, modular and extensible ETL framework designed for orchestration using Airflow and transformation using Spark (AWS Glue compatible).  
It supports flexible I/O, clear project separation, and CI/CD readiness.

---

## Description

This project provides:
- A **core library** to define reusable ETL tasks (`Source`, `Transform`, `Target`)
- A **pipeline workspace** to structure concrete data projects
- A **local simulation environment** with Airflow, Jenkins, SonarQube, and MinIO
- Full support for testability, quality control and industrial-grade deployment

---

## Project Structure

```
bpi_etl/
├── etl_core/             # Framework core (abstract tasks, config, IO, UDFs)
├── pipelines/            # Concrete data pipelines using the framework
│   └── example_project/
├── tests/                # Unit & integration tests
├── docker/               # Custom Dockerfiles
├── docs/                 # MkDocs or Sphinx documentation
├── .env.example          # Environment variables template
├── docker-compose.yml    # Local orchestration (Airflow, Jenkins, etc.)
├── Makefile              # Dev utility commands
└── README.md
```

---

## Project Modules

| Module         | Description |
|----------------|-------------|
| `etl_core.base`        | Abstract base for SourceTask, TransformTask, TargetTask |
| `etl_core.config`      | Global configuration, environment, secrets |
| `etl_core.io.loaders`  | Input connectors: S3, MongoDB, Excel, API... |
| `etl_core.io.writers`  | Output formats: Parquet, JSON, Mongo, S3... |
| `etl_core.udfs`        | Spark UDFs for custom transformation |
| `etl_core.orchestration` | Airflow DAGs, operators, context management |

---

## Technical Choices

- **Task Abstraction**: Based on interfaces for `load()`, `transform()`, `write()`
- **Configuration Management**: `.env` + Python config with environment override
- **Documentation**: MkDocs for auto-generated dev docs
- **Testing**: Pytest with high coverage and modular testing
- **Plugin System**: IO modules (loaders/writers) designed as pluggable

---

## Tech Stack

| Layer       | Tool/Technology           |
|-------------|---------------------------|
| Orchestration | Apache Airflow (LocalExecutor) |
| Transformation | Spark (Glue-compatible) |
| IO Formats  | S3, Parquet, JSON, MongoDB, API |
| CI/CD      | Jenkins + Docker          |
| Code Quality | SonarQube                 |
| Testing   | Pytest                    |
| S3 Simulation | MinIO                     |

---

## Quick Start

```bash
cp .env.example .env
make build
make up
# Access Airflow: http://localhost:8080
# Access Jenkins: http://localhost:8081
# Access SonarQube: http://localhost:9000
# Access MinIO: http://localhost:9001
```

---

## Documentation

To build local docs:

```bash
mkdocs serve
```

---

## 👥 Contributions

This project is designed for scalability and team collaboration.  
New connectors or transformation logic can be easily added by implementing abstract base classes in `etl_core`.

---

## 📝 License

This project is licensed under the [MIT License](LICENSE).  
You are free to use, modify, and distribute it under the conditions stated in the license file.