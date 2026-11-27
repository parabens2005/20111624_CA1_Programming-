# B9CY108 Continuous Assessment One

Rohan Manoj Ujjainwar | Student ID 20111624

`CA1_Report.pdf` is the single combined report for all four tasks, including an electronic assignment cover sheet, specific references and result screenshots. Each task folder contains its own code, original verification evidence and screenshots. Screenshots display labelled captured output and generated data.

## Run

Requirements: .NET 10 SDK, Python 3.10 or later, PostgreSQL for Task 3, and internet access for Task 4. See each task's README for setup, dependencies and sources.

From this student folder:

```powershell
dotnet run --project Task1/HospitalStaffManagement
dotnet test Task1/HospitalStaffManagement.sln
dotnet run --project Task2/StudentRecords.csproj
python -m pip install -r Task3/requirements.txt -r Task4/requirements.txt
python Task3/Que3_server.py
```

Run `python Task3/Que3_client.py` in a second terminal. Configure `DATABASE_URL` for your PostgreSQL installation; verification used `library_registration` at `127.0.0.1:55432`. The server creates its table automatically. All recorded registration details are fictional.

Run `python Task4/Que4.py` for the live web-to-JSON-to-CSV-to-terminal pipeline. Supplied output contains 22 districts and 196 code/area pairs. On this prepared computer, the parent workspace's `.venv/Scripts/python.exe` can replace `python`.

## Submission

The student folder contains one PDF report; the earlier separate reports are superseded. No ZIP is created. Review the code, evidence and report, then submit through Moodle's `CA_ONE_(30%)` link. The final Moodle declaration and upload are completed by the student.

Repository: https://github.com/parabens2005/20111624_CA1_Programming-
