from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    rec = {
        "fio": fio.strip() if isinstance(fio, str) else fio,
        "birthdate": birthdate,
        "group": group.strip() if isinstance(group, str) else group,
        "gpa": float(gpa) if type(gpa) in (int, float) else gpa,
    }
    validate_student(rec)
    return rec


def validate_student(rec):
    if not isinstance(rec, dict) or set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError("Неверный набор ключей записи")

    if not isinstance(rec["fio"], str) or not rec["fio"].strip():
        raise ValueError(f"fio: ожидалась непустая строка, получено {rec['fio']!r}")

    if not isinstance(rec["group"], str) or not rec["group"].strip():
        raise ValueError(f"group: ожидалась непустая строка, получено {rec['group']!r}")

    b = rec["birthdate"]
    if not isinstance(b, str) or len(b) != 10 or b[4] != "-" or b[7] != "-":
        raise ValueError(f"birthdate: ожидался формат YYYY-MM-DD, получено {b!r}")

    try:
        b_date = date.fromisoformat(b)
    except ValueError:
        raise ValueError(f"birthdate: несуществующая дата {b!r}")

    if b_date > date.today():
        raise ValueError(f"birthdate: дата рождения в будущем ({b!r})")

    gpa = rec["gpa"]
    if type(gpa) not in (int, float) or not (0 <= gpa <= 5):
        raise ValueError(f"gpa: ожидалось число от 0 до 5, получено {gpa!r}")


def student_age(rec, today=None):
    validate_student(rec)
    b = date.fromisoformat(rec["birthdate"])
    today = today or date.today()
    age = today.year - b.year
    if (today.month, today.day) < (b.month, b.day):
        age -= 1
    return age

"" or date.today()


def student_to_dict(rec):
    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": float(rec["gpa"]),
    }


def student_from_dict(d):
    if not isinstance(d, dict) or set(d.keys()) != set(STUDENT_FIELDS):
        raise ValueError("Неверный набор ключей в словаре")
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])


def format_student(rec):
    validate_student(rec)
    parts = rec["fio"].split()
    initials = "".join(p[0].upper() + "." for p in parts[1:])
    short_fio = f"{parts[0]} {initials}".strip()
    age = student_age(rec)
    return f"{short_fio} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"

if __name__ == "__main__":
    s1 = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
    print(format_student(s1))

    s2 = make_student("Сидоров Алексей Дмитриевич", "2007-09-20", "БИВТ-26-6-1", 3.85)
    print("Возраст 19 сентября:", student_age(s2, today=date(2026, 9, 19)))
    print("Возраст 20 сентября:", student_age(s2, today=date(2026, 9, 20)))

    make_student("Смирнова Мария Павловна", "2007-01-10", "БИВТ-26-6-2", 7)