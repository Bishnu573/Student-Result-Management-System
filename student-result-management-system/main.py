"""
Student Result Management System
A console-based Python application for managing student records and academic results.
Python 3.9+ | Standard library only
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "students.json"
SUBJECTS = ("English", "Mathematics", "Science", "Computer", "Social Studies")
MAX_MARKS = 100
PASS_MARKS = 35


def load_students() -> list[dict[str, Any]]:
    """Load student records from JSON. Return an empty list if no file exists."""
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            records = json.load(file)
        if not isinstance(records, list):
            raise ValueError("The data file must contain a list of students.")
        return records
    except (json.JSONDecodeError, OSError, ValueError) as exc:
        print(f"\nCould not read student data: {exc}")
        print("Please check data/students.json before continuing.")
        return []


def save_students(students: list[dict[str, Any]]) -> None:
    """Persist all student records as readable JSON."""
    DATA_DIR.mkdir(exist_ok=True)
    temporary_file = DATA_FILE.with_suffix(".tmp")
    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4, ensure_ascii=False)
    temporary_file.replace(DATA_FILE)


def calculate_result(marks: dict[str, int]) -> dict[str, Any]:
    """Calculate total, percentage, grade and pass/fail status."""
    total = sum(marks.values())
    maximum = len(SUBJECTS) * MAX_MARKS
    percentage = (total / maximum) * 100
    passed = all(mark >= PASS_MARKS for mark in marks.values())

    if not passed:
        grade = "F"
        status = "FAIL"
    elif percentage >= 90:
        grade = "A+"
        status = "PASS"
    elif percentage >= 80:
        grade = "A"
        status = "PASS"
    elif percentage >= 70:
        grade = "B"
        status = "PASS"
    elif percentage >= 60:
        grade = "C"
        status = "PASS"
    elif percentage >= 50:
        grade = "D"
        status = "PASS"
    else:
        grade = "E"
        status = "PASS"

    return {
        "total": total,
        "maximum": maximum,
        "percentage": round(percentage, 2),
        "grade": grade,
        "status": status,
    }


def print_header(title: str) -> None:
    print("\n" + "=" * 68)
    print(title.center(68))
    print("=" * 68)


def read_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def read_student_id(students: list[dict[str, Any]], prompt: str = "Enter student ID: ",
                    current_id: str | None = None) -> str:
    while True:
        student_id = input(prompt).strip().upper()
        if not re.fullmatch(r"[A-Z0-9_-]{2,20}", student_id):
            print("Use 2-20 letters, numbers, hyphens or underscores.")
            continue
        if any(s["student_id"] == student_id and student_id != current_id for s in students):
            print("That student ID already exists. Enter a unique ID.")
            continue
        return student_id


def read_marks(existing: dict[str, int] | None = None) -> dict[str, int]:
    marks: dict[str, int] = {}
    print(f"\nEnter marks for each subject (0-{MAX_MARKS}).")
    for subject in SUBJECTS:
        while True:
            old = f" [{existing[subject]}]" if existing else ""
            raw = input(f"{subject}{old}: ").strip()
            if not raw and existing:
                marks[subject] = existing[subject]
                break
            try:
                value = int(raw)
                if 0 <= value <= MAX_MARKS:
                    marks[subject] = value
                    break
                print(f"Marks must be between 0 and {MAX_MARKS}.")
            except ValueError:
                print("Please enter a whole number.")
    return marks


def find_student(students: list[dict[str, Any]], student_id: str) -> dict[str, Any] | None:
    return next((s for s in students if s["student_id"] == student_id.upper()), None)


def format_result(student: dict[str, Any]) -> None:
    result = calculate_result(student["marks"])
    print(f"\nStudent ID : {student['student_id']}")
    print(f"Name       : {student['name']}")
    print(f"Class      : {student['class_name']}")
    print("-" * 48)
    print(f"{'Subject':<22}{'Marks':>10}{'Out of':>12}")
    print("-" * 48)
    for subject in SUBJECTS:
        print(f"{subject:<22}{student['marks'][subject]:>10}{MAX_MARKS:>12}")
    print("-" * 48)
    print(f"Total      : {result['total']} / {result['maximum']}")
    print(f"Percentage : {result['percentage']:.2f}%")
    print(f"Grade      : {result['grade']}")
    print(f"Result     : {result['status']}")
    if result["status"] == "FAIL":
        failed = [name for name, mark in student["marks"].items() if mark < PASS_MARKS]
        print(f"Below pass mark: {', '.join(failed)}")


def add_student(students: list[dict[str, Any]]) -> None:
    print_header("ADD NEW STUDENT")
    student_id = read_student_id(students)
    name = read_non_empty("Student name: ").title()
    class_name = read_non_empty("Class / section: ")
    marks = read_marks()
    student = {"student_id": student_id, "name": name, "class_name": class_name, "marks": marks}
    students.append(student)
    save_students(students)
    print(f"\nStudent {name} added successfully.")


def view_all_students(students: list[dict[str, Any]]) -> None:
    print_header("ALL STUDENT RESULTS")
    if not students:
        print("No student records found. Add a student first.")
        return
    print(f"{'ID':<14}{'NAME':<24}{'CLASS':<12}{'TOTAL':>8}{'PERCENT':>10}{'GRADE':>8}{'STATUS':>10}")
    print("-" * 86)
    for student in sorted(students, key=lambda item: item["name"].lower()):
        result = calculate_result(student["marks"])
        print(f"{student['student_id']:<14}{student['name'][:22]:<24}"
              f"{student['class_name'][:10]:<12}{result['total']:>8}"
              f"{result['percentage']:>9.2f}%{result['grade']:>8}{result['status']:>10}")


def search_student(students: list[dict[str, Any]]) -> None:
    print_header("SEARCH STUDENT")
    query = read_non_empty("Enter student ID or part of the name: ").lower()
    matches = [s for s in students if query in s["student_id"].lower()
               or query in s["name"].lower()]
    if not matches:
        print("No matching student found.")
        return
    for student in matches:
        format_result(student)


def update_student(students: list[dict[str, Any]]) -> None:
    print_header("UPDATE STUDENT")
    student_id = input("Enter student ID to update: ").strip().upper()
    student = find_student(students, student_id)
    if not student:
        print("Student not found.")
        return
    print("Press Enter to keep the current value.")
    new_name = input(f"Name [{student['name']}]: ").strip()
    new_class = input(f"Class / section [{student['class_name']}]: ").strip()
    if new_name:
        student["name"] = new_name.title()
    if new_class:
        student["class_name"] = new_class
    print("\nEnter new marks, or press Enter to keep each existing mark.")
    student["marks"] = read_marks(student["marks"])
    save_students(students)
    print("Student record updated successfully.")


def delete_student(students: list[dict[str, Any]]) -> None:
    print_header("DELETE STUDENT")
    student_id = input("Enter student ID to delete: ").strip().upper()
    student = find_student(students, student_id)
    if not student:
        print("Student not found.")
        return
    confirm = input(f"Delete {student['name']} ({student_id})? Type YES to confirm: ").strip()
    if confirm == "YES":
        students.remove(student)
        save_students(students)
        print("Student deleted successfully.")
    else:
        print("Delete cancelled.")


def class_report(students: list[dict[str, Any]]) -> None:
    print_header("CLASS PERFORMANCE REPORT")
    if not students:
        print("No student records available.")
        return
    results = [(s, calculate_result(s["marks"])) for s in students]
    passed = sum(r["status"] == "PASS" for _, r in results)
    failed = len(results) - passed
    average = sum(r["percentage"] for _, r in results) / len(results)
    topper, top_result = max(results, key=lambda pair: pair[1]["percentage"])
    print(f"Total students : {len(students)}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print(f"Pass percentage: {(passed / len(students)) * 100:.2f}%")
    print(f"Class average  : {average:.2f}%")
    print(f"Top performer  : {topper['name']} ({top_result['percentage']:.2f}%)")


def export_csv(students: list[dict[str, Any]]) -> None:
    """Export a spreadsheet-friendly report to the project folder."""
    import csv

    if not students:
        print("There are no records to export.")
        return
    output_file = Path(__file__).parent / "student_results.csv"
    headers = ["Student ID", "Name", "Class", *SUBJECTS, "Total", "Maximum",
               "Percentage", "Grade", "Status"]
    with output_file.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        for student in students:
            result = calculate_result(student["marks"])
            row = {
                "Student ID": student["student_id"],
                "Name": student["name"],
                "Class": student["class_name"],
                **student["marks"],
                "Total": result["total"],
                "Maximum": result["maximum"],
                "Percentage": result["percentage"],
                "Grade": result["grade"],
                "Status": result["status"],
            }
            writer.writerow(row)
    print(f"Report exported successfully: {output_file.name}")


def show_menu() -> None:
    print_header("STUDENT RESULT MANAGEMENT SYSTEM")
    print("1. Add student")
    print("2. View all student results")
    print("3. Search student")
    print("4. Update student record")
    print("5. Delete student record")
    print("6. Class performance report")
    print("7. Export results to CSV")
    print("0. Exit")
    print("-" * 68)


def main() -> None:
    students = load_students()
    actions = {
        "1": add_student,
        "2": view_all_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
        "6": class_report,
        "7": export_csv,
    }
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("\nThank you for using Student Result Management System. Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(students)
        else:
            print("Invalid option. Please choose a number from the menu.")
        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()
