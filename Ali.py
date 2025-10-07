dic = {
    "username": "ali",
    "pass": "12345678",
    "name": "ali ahmed",
    "age": 21,
    "mail": "ali@mail.ru",
}

tries = 3  # عدد المحاولات

while tries > 0:
    user = input("Enter username: ")
    password = input("Enter password: ")

    if user == dic["username"] and password == dic["pass"]:
        print(f"Welcome {dic['name']}!")
        print("Your info:")
        for key, value in dic.items():
            print(f"{key}: {value}")
        break

    else:
        tries -= 1
        print(f"Wrong credentials. Tries left: {tries}")

        if tries == 0:
            dic.clear()
            print("Account locked and data deleted.")
