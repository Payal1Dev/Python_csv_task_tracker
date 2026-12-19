# Python CSV Task Tracker 
A beginner-friendly Python script to create a CSV file, read rows with `csv.DictReader`, append new entries with `csv.writer`, and verify the updated output.
## What This Script Does
- Creates `tasks.csv` with a `Name,Tasks` header and initial rows
- Reads and prints records using column names (`DictReader`)
- Appends new rows in `"a"` mode without losing earlier data
-  Re-reads the file to confirm the appended records
## File Structure
- `Basics.py` — main CSV practice script
-  `tasks.csv` — generated sample data file
## How to Run 
```bash
python Basics.py ```
## Key Takeaways
- Use `newline=""` while writing CSV files in Python 
- Use `writerow()` for one row and `writerows()` for a list of rows
- Use `"a"` mode to add new rows at the end; read + update + `"w"` if modifying an existing ro
