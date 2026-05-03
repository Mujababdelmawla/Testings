# before fixing the bug 

#def withdraw(amount, balance):
 #   return balance - amount 


# after fixing the bug 

def withdraw(amount, balance):
    if amount > balance:
        raise ValueError("insufficient funds :....!!!")
        
    return balance - amount 