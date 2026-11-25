"""Task 3: receive one library registration per TCP connection and save it."""

import argparse
import json
import os
import re
import socket
import sys
import uuid

import psycopg


MAX_MESSAGE_BYTES = 64 * 1024
SOCKET_TIMEOUT = 15
DEFAULT_DATABASE_URL = "postgresql://postgres@127.0.0.1:55432/library_registration"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS library_members (
    registration_number UUID PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL CHECK (btrim(full_name) <> ''),
    residential_address VARCHAR(300) NOT NULL CHECK (btrim(residential_address) <> ''),
    contact_number VARCHAR(40) NOT NULL CHECK (btrim(contact_number) <> ''),
    email VARCHAR(254) NOT NULL CHECK (btrim(email) <> ''),
    membership_months SMALLINT NOT NULL CHECK (membership_months IN (6, 12)),
    registered_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
)
"""


def receive_json(connection):
    """TCP may split a message across recv calls, so read to the newline."""
    message = bytearray()
    while True:
        chunk = connection.recv(min(4096, MAX_MESSAGE_BYTES + 1 - len(message)))
        if not chunk:
            raise ValueError("The connection closed before a complete message arrived.")
        message.extend(chunk)
        if len(message) > MAX_MESSAGE_BYTES:
            raise ValueError("The registration message is too large.")
        if b"\n" in message:
            line, extra = bytes(message).split(b"\n", 1)
            if extra.strip():
                raise ValueError("Send one JSON registration per connection.")
            try:
                return json.loads(line.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as error:
                raise ValueError("The message must contain valid UTF-8 JSON.") from error


def send_json(connection, response):
    message = json.dumps(response, ensure_ascii=False).encode("utf-8") + b"\n"
    connection.sendall(message)


def validate_details(details):
    """Validate again on the server: a client can bypass console validation."""
    fields = {"full_name", "residential_address", "contact_number", "email", "membership_months"}
    if not isinstance(details, dict) or set(details) != fields:
        raise ValueError("Supply exactly the five required registration fields.")

    limits = {"full_name": 120, "residential_address": 300, "contact_number": 40, "email": 254}
    cleaned = {}
    for field, maximum in limits.items():
        value = details[field]
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > maximum:
            raise ValueError(f"{field} must contain 1 to {maximum} characters.")
        cleaned[field] = value.strip()

    phone = cleaned["contact_number"]
    digit_count = sum(character.isdigit() for character in phone)
    if not re.fullmatch(r"\+?[0-9 ()-]+", phone) or not 7 <= digit_count <= 15:
        raise ValueError("Contact number must contain 7 to 15 digits and optional +, spaces, () or -.")
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", cleaned["email"]):
        raise ValueError("Supply an email address such as name@example.com.")

    # bool is a subclass of int, so check the exact type as well as the value.
    months = details["membership_months"]
    if type(months) is not int or months not in (6, 12):
        raise ValueError("Membership duration must be 6 or 12 months.")
    cleaned["membership_months"] = months
    return cleaned


def initialise_database(database_url):
    with psycopg.connect(database_url, connect_timeout=5) as database:
        database.execute(CREATE_TABLE_SQL)


def save_registration(database_url, details):
    registration_number = uuid.uuid4()
    with psycopg.connect(database_url, connect_timeout=5) as database:
        database.execute(
            """INSERT INTO library_members
               (registration_number, full_name, residential_address,
                contact_number, email, membership_months)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (registration_number, details["full_name"], details["residential_address"],
             details["contact_number"], details["email"], details["membership_months"]),
        )
    # Leaving the connection context commits successfully before this return.
    return str(registration_number)


def handle_client(connection, database_url):
    try:
        details = validate_details(receive_json(connection))
        print("Received and validated all five registration fields.", flush=True)
        registration_number = save_registration(database_url, details)
        print(f"Database commit successful. Registration number: {registration_number}", flush=True)
        response = {"status": "ok", "registration_number": registration_number}
    except (ValueError, TimeoutError) as error:
        response = {"status": "error", "message": str(error)}
        print(f"Registration rejected: {error}", flush=True)
    except psycopg.Error as error:
        # Report no password or connection string to the client or server log.
        print(f"Database operation failed ({type(error).__name__}).", flush=True)
        response = {"status": "error", "message": "Database error: registration was not completed."}

    try:
        send_json(connection, response)
    except OSError:
        print("The client disconnected before receiving the response.", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Task 3 library registration TCP server")
    parser.add_argument("--host", default="127.0.0.1", help="Listening interface (default: localhost)")
    parser.add_argument("--port", type=int, default=5000, help="TCP port (default: 5000)")
    arguments = parser.parse_args()
    if not 1 <= arguments.port <= 65535:
        parser.error("port must be between 1 and 65535")
    database_url = os.environ.get("DATABASE_URL", DEFAULT_DATABASE_URL)

    try:
        initialise_database(database_url)
    except psycopg.Error as error:
        print(f"Cannot initialise PostgreSQL ({type(error).__name__}). Check DATABASE_URL and database access.", file=sys.stderr)
        return 1

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((arguments.host, arguments.port))
            server.listen(5)
            print("PostgreSQL table library_members is ready.", flush=True)
            print(f"TCP server listening on {arguments.host}:{arguments.port}. Press Ctrl+C to stop.", flush=True)
            while True:
                connection, address = server.accept()
                with connection:
                    connection.settimeout(SOCKET_TIMEOUT)
                    print(f"TCP connection established with {address[0]}:{address[1]}.", flush=True)
                    try:
                        handle_client(connection, database_url)
                    except OSError:
                        print("The client connection ended unexpectedly.", flush=True)
    except KeyboardInterrupt:
        print("\nServer stopped.")
        return 0
    except OSError as error:
        print(f"Cannot run TCP server: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
