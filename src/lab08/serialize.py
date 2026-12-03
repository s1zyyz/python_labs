import json
from .models import student_from_dict, student_to_dict


def students_to_json(students, path):
    data = [student_to_dict(s) for s in students]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if not isinstance(raw, list):
        raise ValueError("Ожидался список записей")

    result = []
    for i, item in enumerate(raw, start=1):
        try:
            result.append(student_from_dict(item))
        except ValueError as e:
            raise ValueError(f"Запись №{i}: {e}")
    return result

if __name__ == "__main__":
    from .models import format_student

 
    students = students_from_json("data/lab08/students_input.json")
    for s in students:
        print(format_student(s))
    students_to_json(students, "data/lab08/students_output.json")
    
    