name = input("Enter your name? ")
age = int(input("Enter you age? "))
learning = input("What are you studying?")

print("\n---------- My Profile ---------\n")

name = name.strip().capitalize()
learning = learning.strip().upper()

print((f"Name: {name}"))
print(f"Age: {age}")
print(f"Learning: {learning}\n")

print("-----------------------------\n")



