# Task 3 Library Registration over TCP

This task has two independent Python programs: `Que3_client.py` collects the five required fields and communicates over TCP; `Que3_server.py` validates and stores the registration in PostgreSQL, then returns its unique registration number.

## Requirements

- Python 3.10 or later.
- A running PostgreSQL database named `library_registration` and a PostgreSQL user allowed to create its table and insert records.
- Install the server dependency from this Task3 folder:

```powershell
python -m pip install -r requirements.txt
```

The client uses only Python's standard library.

## Run

In the first VS Code terminal, open the Task3 folder and configure the connection for your PostgreSQL installation. The verification environment uses local port **55432**:

```powershell
$env:DATABASE_URL = "postgresql://postgres@127.0.0.1:55432/library_registration"
python Que3_server.py
```

If your PostgreSQL installation uses the usual port **5432**, change the port in `DATABASE_URL`. Supply database credentials through local PostgreSQL configuration or environment variables such as `PGPASSWORD`; keep passwords out of source files and GitHub.

In a second terminal, open the Task3 folder and run:

```powershell
python Que3_client.py
```

Enter full name, residential address, contact number, email and membership duration (6 or 12 months). The client displays the unique registration number returned after the server commits the record. Stop the server with **Ctrl+C**. The server remains available for later registrations.

Both programs accept `--host` and `--port` options; defaults are `127.0.0.1` and `5000`. The server binds only to the local computer by default.

## Database

The server creates `library_members` automatically. It stores `registration_number` (UUID primary key), `full_name`, `residential_address`, `contact_number`, `email`, `membership_months` (6 or 12), and `registered_at`. An existing database must be created before starting the server.

The server uses parameterized SQL. A PostgreSQL transaction commits before a successful TCP response is sent; database failures return an error response. The UUID primary key enforces uniqueness.

## TCP protocol and validation

One UTF-8 JSON object followed by a newline is sent per connection. The request contains the five form fields; the reply contains `status` and either `registration_number` or `message`. Receive loops handle a JSON message split across multiple TCP packets. Messages are limited to 64 KiB and connections use a 15-second timeout. The client validates input for usability; the server independently validates all fields before storing them.

## Sources and assistance

- Python documentation, **Socket Programming HOWTO**, https://docs.python.org/3/howto/sockets.html (accessed 25 November 2026). Used for TCP sockets, handling partial receives, message framing and connection cleanup.
- Psycopg documentation, **Basic module usage**, https://www.psycopg.org/psycopg3/docs/basic/usage.html (accessed 25 November 2026). Used for connections, parameterized inserts and transaction contexts.
- Assignment brief, **B9CY108 - CA_ONE_30% (3).pdf**, page 6. Source of the registration fields, database choices and TCP requirement.
- OpenAI Codex, this assignment chat, 25 November 2026. Assisted with the design, Python implementation and verification workflow. See the single combined assignment report for all four tasks.
