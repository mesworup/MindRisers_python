# todo:

# login/register ask user
# if register: get username from user and store it in a file
# if login: get username from the user and check if the username exists in the file
def auth():
    try:
        entry=int(input("LOGIN(1) or REGISTER(2): "))
        if entry==1:
            username=input("Enter your username: ")
            f=open("user_list.txt","r")
            a=f.read().split()   # split as spaces
            if username in a:
                print(f"{username} exists in the database.")
            else:
                print("User doesnt exist")
                print("Please Register first.")
            f.close()
        elif entry==2:
            username=input("Enter your username for registration: ")
            f=open("user_list.txt","a")
            f.write(" "+username)
            f.close()
            print(f"{username} added to the database")
    except FileNotFoundError:
        print("File has not been created.")
auth()   

# Accounting (.txt, .json)
# login/register ask user
# if register: get username, password(optional) from user and store it in a file
# if login: get username from the user and check if the username exists in the file
# show 2 options: read balance, add balance
# if add: get the amount to add and print out the sum of entered amout and the initial data also store it in a file in dict format
#       {{username: amount}}
# if read: print out the balance of that user

def auth():
    try:
        entry=int(input("LOGIN(1) or REGISTER(2): "))
        if entry==1:
            username=input("Enter your username: ")
            f=open("user_list2.txt","r")
            a=f.read().splitlines()  # separate lines ma split 
            f.close()      
            if username in a:
                print(f"{username} exists in the database.")
                acc=int(input("Enter 1.Read balance 2.Add balance: "))
                if acc==1:
                    f=open("user_list2.txt","r")
                    for i in f: # one line at a time ma read garxa// first loop ma <ram 500>
                        data=i.split() # aba yesley chai <ram 500> lai as a line by line list ["ram","500"] yesari split garxa
                        if data[0]==username: # ["ram","500"] yo list ma 0 index ma user and 1 ma balnce
                            print("Balance= ", data[1])
                    f.close()
                    
                elif acc==2:
                    amt=int(input("Enter the amount: "))
                    f = open("user_list2.txt", "r")
                    lines=f.readlines()
                    f.close()
                    f=open("userlist2.txt","w")
                    
                    for line in lines:
                        data= line.split()
                        if data[0]==username:
                            balance=int(data[1])+ amt
                            f.write(username + " "+ str(balance)+"\n")
                            print("New balance =", balance)
                        else:
                            f.write(line)
                    f.close()
            else:
                print("User doesnt exist")
                print("Please Register first.")
            f.close()
        elif entry==2:
            username=input("Enter your username for registration: ")
            f=open("user_list2.txt","a")
            f.write(" "+username)
            f.close()
            print(f"{username} added to the database")
    except FileNotFoundError:
        print("File has not been created.")
auth()   