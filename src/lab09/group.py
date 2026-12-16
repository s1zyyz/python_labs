import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

def save_students(path, students):
    for student in students:
        validate_student(student)

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)


def ensure_storage(path):
    path = Path(path)
    if not path.exists():
        save_students(path, [])


def load_students(path):
    ensure_storage(path)
    students = []

    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError("Ожидался заголовок fio,birthdate,group,gpa")

        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Строка {reader.line_num}: ожидалось четыре поля")

            try:
                row["gpa"] = float(row["gpa"])
                student = student_from_dict(row)
            except ValueError as error:
                raise ValueError(f"Строка {reader.line_num}: {error}") from error

            students.append(student)

    return students





def add_student(path, student):
    validate_student(student)
    students = load_students(path)
    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None):
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("Сортировка возможна по fio или gpa")

    students = load_students(path)
    if sort_by is None:
        return students

    return sorted(students, key=lambda student: student[sort_by])


def find_students(path, substr):
    query = substr.casefold()
    found = []

    for student in load_students(path):
        if query in student["fio"].casefold():
            found.append(student)

    return found


def remove_student(path, fio):
    students = load_students(path)
    remaining = []

    for student in students:
        if student["fio"] != fio:
            remaining.append(student)

    removed = len(students) - len(remaining)
    if removed > 0:
        save_students(path, remaining)

    return removed


def update_student(path, fio, **fields):
    for name in fields:
        if name not in STUDENT_FIELDS:
            raise KeyError(name)

    students = load_students(path)

    for index, student in enumerate(students):
        if student["fio"] == fio:
            students[index] = {**student, **fields}
            save_students(path, students)
            return True

    return False