password='@#F123'
x=False

for indx in range(0, len(password) ):
    password_character = password[indx]
    print(indx, password_character)

    if( password_character >='A' and password_character<='Z'):
        x=True
        print("PAssword has a alphabat:", password_character)


print("x::", x)