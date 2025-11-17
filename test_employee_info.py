import employee_info as empinfo
from employee_info import employee_data as empdata

def test_get_employees_agerange():
    expected = [empdata[1], empdata[2]]

    result = empinfo.get_employees_by_age_range(20, 26)
    assert(expected == result)

def test_calculate_average_salary():
    expected = 60166.67
    result = empinfo.calculate_average_salary()

    assert(expected == result)

def test_get_employees_department():
    expected = [empdata[3], empdata[4]]
    result = empinfo.get_employees_by_dept("Engineering")

    assert(expected == result)