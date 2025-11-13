import Lab2.BMI

def test_bmi_normal_weight():
    expected = 0

    result = Lab2.BMI.calculate_bmi(1.67, 60)

    assert(result == expected)


def test_bmi_over_weight():
    expected = 1

    result = Lab2.BMI.calculate_bmi(1.67, 80)

    assert(result == expected)


def test_bmi_under_weight():
    expected = -1

    result = Lab2.BMI.calculate_bmi(1.67, 35)

    assert(result == expected)


