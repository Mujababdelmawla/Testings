import pytest 

from bank import withdraw 

def test_withdraw_valid_amount():
    assert withdraw(50, 100) == 50 

def test_withdraw_exact_balance():
    assert withdraw(100, 100) == 0

def test_withdraw_insufficient_funds():
    with pytest.raises(ValueError):
        withdraw(200, 100)
