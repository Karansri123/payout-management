## Design Choices

- We picked Flask because it is lightweight and good for REST APIs.
- Simpler database handling and model relationships with SQLAlchemy ORM.
- We chose to use SQLite for the ease of local set up and development.
- The business logic is separated into the service layer to improve maintainability and readability.
- REST APIs offer a clean and scalable interface.## Trade-offs

- SQLite is great for development, but not the best for production systems at scale
Authentication and authorisation were not implemented as they were out of scope for this assignment.
- Advance payouts are manually triggered through an API, instead of a scheduled background job, to keep the implementation simple.


System Architecture

The project follows a simple layered architecture:

Client (Postman)
        │
        ▼
   Flask Routes
        │
        ▼
 Service Layer
        │
        ▼
 SQLAlchemy ORM
        │
        ▼
   SQLite Database