cred={
    "Ram":"1234",
    "Shyam":"1111",
    "Sita":"2222",
    "Hari":"3333",
}
user=input("Enter your username: ")

if user in cred:
    pwd=input("Enter your password: ")
    if pwd==cred[user]:
        print(f"Welcome {user}")
    else:
        print("Incorrect Password")
else:
    print("User doesnt exist.")