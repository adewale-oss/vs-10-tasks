from school import services


def test_failing_average_is_f():
    assert services.letter_grade(30) == "F"


def test_grade_boundaries():
    assert services.letter_grade(75) == "A"
    assert services.letter_grade(65) == "B"
    assert services.letter_grade(55) == "C"


def test_missing_scores_are_ignored():
    assert services.average_score([80, None, 60]) == 70
