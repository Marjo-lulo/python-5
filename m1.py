ma = input("Enter a username: ")

if len(ma) > 12:
    print("Your username can't be longer than 12 characters")
elif not ma.find(" ") == -1:
    print("Your username can't contain spaces")
elif not ma.isalpha() == False:
    print("Your username isn't alphanumeric")
else:
    print(f"Welcome {ma}")
