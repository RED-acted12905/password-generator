import random 

letters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

password = ""

leng = int(input("Введите длину пароля: "))
for i in range(leng):
    password = password + random.choice(letters)

print(password)
