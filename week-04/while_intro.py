# Bloque A
n = 1
while n <= 3:
    print(n)
    n += 1

# Bloque B
balance = 100
while balance > 0:
    balance -= 30
    print(balance)

# Bloque C
for i in range(10):
    if i == 4:
        break
    print(i)

# Bloque D
for i in range(5):
    if i == 2:
        continue
    print(i)

# Bloque E: El patrón de cualquier menú
while True: 
    answer = input("Type something ('exit' to quit): ")
    if answer == "exit":
        break
    print(f"You typed: {answer}")
print("Bye!")

