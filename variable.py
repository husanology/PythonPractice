#Variable = A container for a value (string, integer, float, boolean)
#           A variable behaves as if it was the value it contains

#Strings
first_name = "Bro"
string = "Me"

print(f"Hello {first_name}")
print(f"Do you secretly hate {string}?")

#integers = whole Numbers
age = 25
qty = int(3.5)
print(f"You are {age} years old so you are basically an unc.")
print(qty)


#float = contains decimal

price = 10.99
print(int(price))
print(float(price))

#boolean = true/false

is_student = True
print(f"Are you a student? {is_student}")

if is_student:
    print("You are a student.")
else:
    print("You are NOT a student.")