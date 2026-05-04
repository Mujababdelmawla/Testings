from calculater import add, multiple

def test_add():
    assert add(10, 20) == 30 

def test_multiple():
    assert multiple(90, 10) == 900




# pytest --cov=calculater.py