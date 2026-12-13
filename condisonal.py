age = int(input("Enter Your Age: "))

if age < 0:
    print("Age can't be negative")

elif age < 18:
    print("You are child")

elif age < 35:
    print("You are adult")

else:
    print("You are old")