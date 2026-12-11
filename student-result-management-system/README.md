# Student Result Management System

A menu-driven, console-based Python project for storing student records and managing academic results.

## Features

- Add, view, search, update and delete student records
- Calculate total marks, percentage, grade and pass/fail status
- Subject-wise pass validation (minimum 35 marks per subject)
- Class performance report with pass rate, average and topper
- Save records automatically in a JSON file
- Export results to CSV for Excel or Google Sheets
- Input validation and duplicate student-ID protection

## Technology

- Python 3.9+
- Python standard library (`json`, `csv`, `pathlib`, `re`)
- No third-party packages required

## Project structure

```text
student-result-management-system/
├── main.py
├── README.md
├── .gitignore
└── data/
    └── .gitkeep
```

The `data/students.json` file is created automatically the first time you add a student. It is intentionally excluded from Git so personal student records are not uploaded.

## Run in VS Code

1. Install Python 3.9 or later.
2. Extract this project ZIP.
3. Open the extracted `student-result-management-system` folder in VS Code.
4. Open **Terminal → New Terminal**.
5. Run:

   ```bash
   python main.py
   ```

   On some Windows installations, use:

   ```powershell
   py main.py
   ```

6. Choose an option from the menu and follow the prompts.

## Grading rules

| Percentage | Grade |
|---:|:---:|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| 35–49.99 | E |
| Below 35 in any subject, or overall below 35% | F / FAIL |

A student must score at least 35 in **every subject** to pass.

## Upload to GitHub

Create an empty repository on GitHub (for example, `student-result-management-system`). Do not initialize it with a README if you already have this project README.

In the VS Code terminal, from the project folder, run:

```bash
git init
git add .
git commit -m "Initial commit: Student Result Management System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/student-result-management-system.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git says the remote already exists, use:

```bash
git remote set-url origin https://github.com/YOUR-USERNAME/student-result-management-system.git
```

Then run `git push -u origin main` again.

## Important

This is an educational console application, not a production school information system. For real student data, add authentication, role-based permissions, backups, encryption and a secure database before deployment.
