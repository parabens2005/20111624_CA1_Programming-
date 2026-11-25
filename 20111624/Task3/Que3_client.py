"""Task 3: collect a library registration and send it to the TCP server."""

import argparse
import json
import re
import socket
import sys
import uuid


MAX_MESSAGE_BYTES = 64 * 1024
SOCKET_TIMEOUT = 15


def read_text(prompt, maximum):
    while True:
        value = input(prompt).strip()
        if value and len(value) <= maximum:
            return value
        print(f"Enter between 1 and {maximum} characters.")


def collect_details():
    full_name = read_text("Full name: ", 120)
    residential_address = read_text("Residential address: ", 300)

    while True:
        contact_number = read_text("Contact number: ", 40)
        digit_count = sum(character.isdigit() for character in contact_number)
        if re.fullmatch(r"\+?[0-9 ()-]+", contact_number) and 7 <= digit_count <= 15:
            break
        print("Enter 7 to 15 digits; +, spaces, () and - are allowed.")

    while True:
        email = read_text("Email address: ", 254)
        if re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
            break
        print("Enter an email address such as name@example.com.")

    while True:
        membership = input("Membership duration (6 or 12 months): ").strip()
        if membership in ("6", "12"):
            break
        print("Choose 6 or 12 months.")

    return {
        "full_name": full_name,
        "residential_address": residential_address,
        "contact_number": contact_number,
        "email": email,
        "membership_months": int(membership),
    }


def receive_response(connection):
    message = bytearray()
    while True:
        chunk = connection.recv(min(4096, MAX_MESSAGE_BYTES + 1 - len(message)))
        if not chunk:
            raise ValueError("The server closed the connection before sending a complete response.")
        message.extend(chunk)
        if len(message) > MAX_MESSAGE_BYTES:
            raise ValueError("The server response is too large.")
        if b"\n" in message:
            line, extra = bytes(message).split(b"\n", 1)
            if extra.strip():
                raise ValueError("The server sent more than one response.")
            try:
                response = json.loads(line.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as error:
                raise ValueError("The server sent an invalid JSON response.") from error
            if not isinstance(response, dict) or response.get("status") not in ("ok", "error"):
                raise ValueError("The server sent an unexpected response format.")
            return response


def main():
    parser = argparse.ArgumentParser(description="Task 3 library registration TCP client")
    parser.add_argument("--host", default="127.0.0.1", help="Server address (default: localhost)")
    parser.add_argument("--port", type=int, default=5000, help="Server TCP port (default: 5000)")
    arguments = parser.parse_args()
    if not 1 <= arguments.port <= 65535:
        parser.error("port must be between 1 and 65535")

    print("ONLINE LIBRARY REGISTRATION")
    try:
        details = collect_details()
        with socket.create_connection((arguments.host, arguments.port), timeout=SOCKET_TIMEOUT) as connection:
            connection.settimeout(SOCKET_TIMEOUT)
            print(f"TCP connection established with {arguments.host}:{arguments.port}.")
            message = json.dumps(details, ensure_ascii=False).encode("utf-8") + b"\n"
            connection.sendall(message)
            print("All five registration fields sent to the server.")
            response = receive_response(connection)

        if response["status"] == "error":
            print(f"Registration failed: {response.get('message', 'Unknown server error.')}")
            return 1

        registration_number = response.get("registration_number")
        if not isinstance(registration_number, str):
            raise ValueError("The server response has no registration number.")
        try:
            uuid.UUID(registration_number)
        except ValueError as error:
            raise ValueError("The server returned an invalid registration number.") from error
        print("Registration saved successfully.")
        print(f"Your unique registration number: {registration_number}")
        return 0
    except EOFError:
        print("\nRegistration cancelled: input ended.")
        return 1
    except KeyboardInterrupt:
        print("\nRegistration cancelled.")
        return 1
    except (OSError, ValueError) as error:
        print(f"Registration could not be completed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
