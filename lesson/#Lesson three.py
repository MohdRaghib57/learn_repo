#Lesson three


#input() --> type of function which prompts the user to enter data and in return it gives the data in STRING class
# WHEN WE ACCEPT USER INPUT IT RETURN DATA IN "str() class"


name = input("What is your name?")
age = int(input ("How old are you?"))
#on the age code we type casted the whole input function
# bcz input can store data only in str() class
# in order to perform arethamatic operation we changed it to int()


age += 1
print(f"Yor name is {name}")
print(F"HAPPY BIRTHDAY{name}"
      F" You are {age} years old")