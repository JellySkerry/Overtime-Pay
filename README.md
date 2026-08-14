A lightweight Python script designed to process employee timesheets from a text file, calculate regular and overtime pay, and present a formatted summary table in the terminal.

Features
Automatic Overtime Calculation: Standard hours are capped at 40.0 hours. Hours worked beyond 40 are automatically calculated at a 1.5x multiplier.

Formatted Console Output: Displays employee metrics (Name, Regular Hours, Overtime Hours, Regular Pay, Overtime Pay, Total Pay) in aligned, tabular columns.

Robust Error Handling:

Gracefully handles missing input files (timesheet.txt).

Skips malformed or corrupt rows without crashing, printing clear line-by-line warnings.

Ignores empty blank lines automatically.

File Structure & Format
The script expects an input file named timesheet.txt located in the same directory as the Python file.

Input Format
Each line in timesheet.txt must follow a comma-separated format:

[Example] 
Employee Name, Hours Worked, Hourly Rate

John Doe, 40, 25.00
Jane Smith, 45, 30.50
Bob Johnson, 38.5, 20.00
