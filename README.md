# Advanced Programming Techniques – CA1

## MSc Cybersecurity | Dublin Business School

**Student ID:** 20111624  
**Module:** B9CY108 – Advanced Programming Techniques  
**Assessment:** Continuous Assessment 1

---

## Project Overview

This repository contains the implementation of four programming tasks developed as part of the Advanced Programming Techniques continuous assessment.

The project demonstrates practical programming skills using C# and Python, covering object-oriented programming, data structures, network communication, database integration, web scraping and data processing.

## Repository Structure

```text
20111624/
│
├── Task1/
│   ├── HospitalStaffManagement/
│   ├── HospitalStaffManagement.Tests/
│   ├── Evidence/
│   └── Screenshots/
│
├── Task2/
│   ├── Student Records Management
│   ├── Evidence/
│   └── Screenshots/
│
├── Task3/
│   ├── Que3_client.py
│   ├── Que3_server.py
│   ├── requirements.txt
│   ├── Evidence/
│   └── Screenshots/
│
└── Task4/
    ├── Que4.py
    ├── dublin_postal_districts.json
    ├── dublin_postal_districts.csv
    ├── requirements.txt
    ├── Evidence/
    └── Screenshots/
```

---

## Task 1 – Hospital Staff Management System

**Language:** C#

Developed an object-oriented hospital staff management application to manage different categories of hospital employees.

### Key Features
- Abstract base class for common staff properties and behaviour.
- Inheritance using Doctor, Nurse and Administrative Staff classes.
- Encapsulation through controlled property access.
- Polymorphism for different staff duties.
- Add and display hospital staff members.
- Search staff using unique staff IDs.
- Input validation and duplicate ID prevention.

### Testing
The project includes a separate unit testing project using MSTest.

**Recorded result: 10/10 unit tests passed.**

---

## Task 2 – Student Records Management

**Language:** C#

Implemented a student record management application using the Dictionary data structure.

### Key Features
- Stores 20 student records.
- Uses student IDs as unique dictionary keys.
- Retrieves student information using `TryGetValue()`.
- Displays student names and three assignment module results.
- Handles unknown, blank and malformed student IDs.
- Supports repeated searches until the user exits.

### Testing
The recorded verification covers student retrieval, expected module results, invalid input handling and application exit behaviour.

**Recorded result: 19/19 verification checks passed.**

---

## Task 3 – Library Registration System

**Language:** Python  
**Database:** PostgreSQL  
**Communication:** TCP Sockets

Developed a client-server application that collects library membership information and stores registration details in a PostgreSQL database.

### Key Features
- Separate Python TCP client and server.
- JSON-based communication.
- Collection of five registration fields:
  - Full name
  - Residential address
  - Contact number
  - Email address
  - Membership duration
- Supports six-month and twelve-month memberships.
- Generates unique UUID registration numbers.
- PostgreSQL database integration using Psycopg.
- Parameterized SQL queries.
- Server-side input validation.
- Transaction handling and persistent storage.
- Handles malformed requests and fragmented TCP messages.

### Security and Reliability
The application uses parameterized SQL to reduce SQL injection risks, validates incoming requests on the server and applies message-size limits and socket timeouts.

**Recorded result: 36/36 integration verification checks passed.**

---

## Task 4 – Dublin Postal District Web Scraping

**Language:** Python

Developed a web scraping application to collect information about Dublin postal districts and export the extracted information into JSON and CSV formats.

### Libraries Used

| Library | Purpose |
|---|---|
| Requests | Retrieve webpage content |
| Beautiful Soup | Parse HTML and extract information |
| JSON | Store structured data |
| CSV | Export tabular data |

### Key Features
- Retrieves information from the Dublin postal districts webpage.
- Extracts postal district codes and associated areas.
- Generates a structured JSON file.
- Converts JSON information into CSV format.
- Reads the generated CSV file.
- Displays extracted records in the terminal.
- Handles HTTP and parsing errors.
- Records source metadata and SHA-256 file hashes.

### Recorded Output
- 22 postal districts.
- 196 CSV data rows.
- HTTP response status: 200.
- SHA-256 hashes recorded for generated files.

---

## Technologies Used

- C#
- .NET
- MSTest
- Python
- TCP/IP Socket Programming
- JSON
- PostgreSQL
- Psycopg
- Requests
- Beautiful Soup
- CSV
- Git and GitHub
- Visual Studio Code
- pgAdmin

---

## Running the Python Applications

### Task 3 – Library Registration

Install dependencies:

```bash
cd 20111624/Task3
python -m pip install -r requirements.txt
```

Start the server:

```bash
python Que3_server.py
```

Run the client in a separate terminal:

```bash
python Que3_client.py
```

Configure the PostgreSQL connection using the `DATABASE_URL` environment variable before starting the server.

### Task 4 – Web Scraping

Install dependencies:

```bash
cd 20111624/Task4
python -m pip install -r requirements.txt
```

Run:

```bash
python Que4.py
```

The application generates the JSON and CSV output files in the Task4 directory.

### C# Applications

Open the relevant C# project in Visual Studio or Visual Studio Code with the .NET SDK installed.

Build and run the projects using the appropriate `.csproj` files.

---

## Testing and Evidence

The repository includes test results, verification summaries, screenshots and generated output files.

| Task | Recorded testing result |
|---|---:|
| Task 1 | 10/10 unit tests |
| Task 2 | 19/19 verification checks |
| Task 3 | 36/36 integration checks |
| Task 4 | 22 districts and 196 CSV rows |

These figures represent the verification evidence committed to the repository.

---

## Learning Outcomes

This project demonstrates practical understanding of:

- Object-oriented programming principles.
- Data structures and efficient data retrieval.
- Software testing and input validation.
- Client-server communication using TCP.
- Database connectivity and persistent storage.
- Secure database query practices.
- Web scraping and HTML parsing.
- JSON and CSV data processing.
- Source control and project documentation.

---

## Repository

**GitHub:**  
https://github.com/parabens2005/20111624_CA1_Programming-.git

---

*Developed as part of the MSc Cybersecurity programme at Dublin Business School.*
