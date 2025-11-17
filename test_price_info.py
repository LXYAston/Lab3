import price_info as prinfo

def test_total_cost_shopping():
    expected = 46.75
    result = prinfo.total_cost_shopping()
    assert(result == expected)


def test_cost_of_fruits():
    expected = 2.70 * 3 
    result = prinfo.cost_of_fruits("pineapple", 3)
    assert(result == round(expected, 2))