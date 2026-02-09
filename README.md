SAAS-INVENTORY\_API



A backend REST API built with FastAPI for managing products, inventory, and orders in a multi-tenant SaaS environment. The system enforces data integrity by automatically creating inventory records for each product, preventing overselling through row-level locking, and handling stock updates atomically using database transactions.



The project follows a clean, layered architecture with separate database models, service-layer business logic, and Pydantic schemas for API contracts. It uses PostgreSQL with SQLAlchemy ORM and Alembic for schema migrations, ensuring reliable data modeling and versioned database changes.



Key features include product management, real-time inventory tracking, safe stock increase/decrease operations, and concurrency control using SELECT FOR UPDATE. The API is fully documented via OpenAPI/Swagger and designed to scale as additional modules such as orders, users, and authentication are added.



TECH STACK



* FastAPI
* Python
* PostgreSQL
* Alembic
* SQLAlchemy
* Pydantic
