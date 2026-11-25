# Task 4 Dublin Postal Districts

Run with Python 3.10 or later from the Task4 folder:

```powershell
python -m pip install -r requirements.txt
python Que4.py
```

The program downloads the assignment's Wikipedia article with a timeout, parses each numbered postal-district section, and writes `dublin_postal_districts.json` in the required shape: a district code maps directly to a list of area names. It then reads that JSON file to write `dublin_postal_districts.csv`, reads the CSV, validates the round trip, and displays every CSV row in the terminal. Outputs are always placed beside the script.

Area names include unlinked places and named subareas. Coverage qualifiers such as "parts of" are removed; unrelated buildings, historical notes and the separate A/K County Dublin routing-key section are excluded. The 22 historic D districts include D6W.

`Evidence/source_metadata.json` records source URL, UTC retrieval time, article revision when available, SHA-256 hashes and output counts. HTTP or parser failures produce a nonzero exit status; the program does not silently substitute old data. For a separately retained HTML snapshot, `python Que4.py --html path/to/source_page.html` supports reproducible parser checking and labels the input as saved HTML.

Sources accessed 25 November 2026:

- Wikipedia, **List of Dublin postal districts**: https://en.wikipedia.org/wiki/List_of_Dublin_postal_districts — assigned source of district codes and area names.
- Beautiful Soup documentation: https://www.crummy.com/software/BeautifulSoup/bs4/doc/ — HTML headings, paragraph traversal and text extraction.
- Requests documentation: https://requests.readthedocs.io/en/latest/user/quickstart/ — HTTP request headers, timeouts and status checks.
- Python JSON documentation: https://docs.python.org/3/library/json.html and CSV documentation: https://docs.python.org/3/library/csv.html — UTF-8 serialization, quoted CSV fields and reading the generated files.
- OpenAI Codex, this assignment chat, 25 November 2026 — implementation, verification and evidence preparation; detailed attribution also appears in the single combined report.
