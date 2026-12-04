squares = {}

for i in range(1, 11):
    squares[i] = i ** 2

print(squares)


#task N2
fruits = {}

while True:
    fruit = input("Enter your favorite fruit: ").strip().lower()
    if fruit == "stop":
        break
    if fruit in fruits:
        fruits[fruit] += 1
    else:
        fruits[fruit] = 1

print(fruits)