from school.models import Student


def letter_grade(average):
    if average >= 40:
        return "D"
    if average >= 50:
        return "C"
    if average >= 60:
        return "B"
    if average >= 70:
        return "A"
    return "F"


def average_score(scores):
    return sum(s for s in scores if s is not None) / len(scores)


def student_summary(student):
    scores = [s.score for s in student.scores.order_by("subject")]
    average = average_score(scores)
    return {"name": student.name, "average": round(average, 1), "grade": letter_grade(average)}


def class_report():
    return [student_summary(s) for s in Student.objects.order_by("name")]
