# typecasting = the Process of converting a value from one data type to another
# In Python, you can use built-in functions to perform typecasting.

name = "Benito"
age = 20
gpa = 3.2
is_student = True

#print(type(name)) # Output: <class 'str'>
#print(type(age)) # Output: <class 'int'>>
#print(type(gpa)) # Output: <class 'float'>
#print(type(is_student)) # Output: <class 'bool'>

#Explicit typecasting
age = float(age) # Convert age from int to float
print(age) # Output: 20.0

gpa = int(gpa) # Convert gpa from float to int
print(gpa) # Output: 3

is_student = str(is_student) # Convert is_student from bool to str
print(is_student) # Output: "True"

age = bool(age) # Convert age from float to bool
print(age) # Output: True (because 20.0 is considered True in Python)
# any number other than 0 is considered True, and 0 is considered False

#Implicit typecasting
x = 2
y = 2.0

x = x / y

print(x) # Output: 1.0