name = input("Enter your name? ")
grade = int(input("Enter your grade our of 100 ? "))

if grade < 0 or grade > 100:
    print("Enter a valid grade.")
elif grade >= 90 and grade <= 100:
    print(f"{name}'s grade A")
elif grade >= 80 and grade < 90 : 
    print(f"{name}'s grade B")
elif grade >= 70 and grade < 80: 
    print(f"{name}'s grade C")
elif grade >= 60 and grade < 70: 
    print(f"{name}'s grade D")
else:
    print(f"{name} got F")
