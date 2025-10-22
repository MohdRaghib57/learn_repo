# if statement :-->  run a code if some condition is met
# else --> do something else




#taking input, user must be 18+, under 100

age = int(input("Enter age: "))
if age >=100 :
    print("You must be under 100 years old! ")
elif age >= 18:
    print("You are eligible")
elif age < 0:
    print("You typed invalid age!")
else:
    print("You must be 18+  ")




