def calculate_average(marks):
    if not marks:
        raise ValueError("Marks list cannot be empty")

    return sum(marks) / len(marks)


def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def is_pass(average):
    return average >= 40
