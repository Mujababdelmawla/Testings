from test_app import withdraw 

balance = 100

try:
    print(f"the current balance is : ${balance}...")
    
    amount = 200 

    print(f"withdrawing .... ${amount}")

    balance = withdraw(amount, balance )

    print(f"the new available balance is : ${balance}")


except ValueError as e:
    print(f"Error: {e}")