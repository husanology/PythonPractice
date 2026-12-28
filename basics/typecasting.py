#typecasting = The process of converting a value of one data type to another

#Explicit typecasting: manually changing the daata types
name = "Husan"
age = 19
gpa = 9.8
student = True

age = float(age)
print(age)

gpa = int(gpa)
print(gpa)

student = str(student)
print(student)

age = bool(age)
print(age)

print(type(name))
print(type(age))
print(type(gpa))
print(type(student))

#Implicit Type casting
x=2
y=2.0

x=x/y
print(x)
print(type(x))