# B9CY108 Continuous Assessment One

This repository contains the four programming tasks for student **20111624**. The work combines C# object-oriented programming and student-record lookup with Python TCP networking, PostgreSQL, and web-data processing.

## Tasks

| Task | Project | Summary |
| --- | --- | --- |
| 1 | [Hospital staff management](20111624/Task1/README.md) | C# console application using an abstract staff base class, three staff types, in-memory management, duplicate-ID protection, and case-insensitive search. Includes MSTest coverage. |
| 2 | [Student records](20111624/Task2/README.md) | C# console application that looks up 20 student records by ID in a dictionary and displays their module marks and grades. |
| 3 | [Library registration over TCP](20111624/Task3/README.md) | Python client and server exchange validated JSON registrations over TCP; the server stores records in PostgreSQL and returns a unique registration number. |
| 4 | [Dublin postal districts](20111624/Task4/README.md) | Python downloads and parses postal-district data, writes JSON and CSV outputs, validates the round trip, and prints the CSV rows. |

## Requirements

- .NET 10 SDK for Tasks 1 and 2.
- Python 3.10 or later for Tasks 3 and 4.
- PostgreSQL for Task 3.
- Internet access for Task 4's live source download. The Task 4 script also supports parsing a saved HTML snapshot.

Install the Python dependencies from the repository root:

```powershell
python -m pip install -r .\20111624\Task3\requirements.txt -r .\20111624\Task4\requirements.txt
```

## Run

From the repository root, run either C# application:

```powershell
dotnet run --project .\20111624\Task1\HospitalStaffManagement\HospitalStaffManagement.csproj
dotnet run --project .\20111624\Task2\StudentRecords.csproj
```

Run Task 1's tests:

```powershell
dotnet test .\20111624\Task1\HospitalStaffManagement.sln
```

For Task 3, start PostgreSQL, configure `DATABASE_URL`, and run `Que3_server.py` and `Que3_client.py` in separate terminals. Task 4 can be run with:

```powershell
python .\20111624\Task4\Que4.py
```

See each task's README for detailed setup, options, validation behavior, and evidence.

## Submission and evidence

The [student folder README](20111624/README.md) describes the combined report, evidence, and submission layout. The single report for all four tasks is [CA1_Report.pdf](20111624/CA1_Report.pdf). Task-specific `Evidence` folders contain captured inputs, outputs, and verification results; Tasks 1 and 2 also include screenshots.

Task 3 binary request fixtures (`*.bin`) are excluded from version control. The source and text-based evidence remain documented in the Task 3 folder.
