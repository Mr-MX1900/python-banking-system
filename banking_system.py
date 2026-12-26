username=input("username: ")
if username == "admin":

    password=input("password: ")
    if password == "12345" :

        if username == "admin" and password == "12345":
            balance=float(input("balance: "))
            withdrawal=float(input("withdrawal: "))

        if withdrawal <= 5000:

            if withdrawal > balance :
                print("insufficient balance")

            elif withdrawal <= 0 :
                print("invalid amount")

            else :
                print("successful.")
                balance-=withdrawal
                print(f"your new balance is {balance}.")

        else:
            print("Daily withdrawal limit exceeded")


    else:
        print("invalid password")

else:
    print("invalid username.")
