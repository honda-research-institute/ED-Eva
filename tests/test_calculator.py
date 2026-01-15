from package_name.Calculator import Calculator


def test_add():
    number_1 = 3
    number_2 = 5
    c = Calculator(number_1, number_2)
    assert c.add_nums() == 8


def test_sub():
    number_1 = 3
    number_2 = 5
    c = Calculator(number_1, number_2)
    assert c.sub_nums() == -2


def test_mul():
    number_1 = 3
    number_2 = 5
    c = Calculator(number_1, number_2)
    assert c.mul_nums() == 15


def test_div():
    number_1 = 3
    number_2 = 5
    c = Calculator(number_1, number_2)
    assert c.div_nums() == 0.6
