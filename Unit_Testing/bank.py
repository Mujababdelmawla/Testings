def withdraw(amount, balance):
    if amount > balance:
        raise ValueError("insufficient funds:....!")

    return balance - amount 