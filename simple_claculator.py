users={}

choise = input("enter register or login:")

if choise == ("register") :
    username = input("enter user name:")
    password = input("enter password:")

    users[username] = password 

elif choise == ("login"):
    if username in users and users[username] == password :

        print("login successfull")

    else :
        print("login failed")



