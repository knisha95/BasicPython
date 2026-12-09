# Variable : It is a container where we store data
# Identifier : It is a name given to that container

### Variable Naming Rules

# creating single variable
x = 10
print(x)
print(type(x))

# creating multiple variables
x = 10
y = 20
print(x, y)

x, y = 10, 20
print(x, y)

"""
x = 10
y = 10
-------
x, y = 10, 10
--------------
x = y = 10
"""

"""
x = input()
print(x)
print(type(x))
"""

"""
y = int(input())
print(y)
print(type(y))
"""

"""
y = int(input("Enter a number: "))
print(y)
print(type(y))
"""

# lower case, upper case and combination of lower & upper case allowed

name = "Mohit"
print(name)
Name = "Nisha"
print(Name)
NAME = "Ishwari"
print(NAME)
Name12 = "Aditi"
print(Name12)

# only number and starting with number not allowed
"""
12 = "Mohit"
print(12)

123name = "Aditi"
print(123name)
"""

name12 = "Asiya"
print(name12)

# Keywords as a name not allowed
"""
True = 12
print(True)
"""

# Space not allowed
"""
Full Name: "xyz"
print(FullName)
"""

# Special characters are not allowed
"""
Name$ = "Aditi"
print(Name$)
"""

full_name = "xyz"
print(full_name)

# Variable name should be meaning full in nature
"""
 asdadwerewrwe = 10
 print(asdadwerewrwe)
 """

# Dynamic Typing
x = 10
x = 20
print(x)

x = 10
x = y
y+=20
x = y
print(x)

"""
x1 = 10 #
def num():
    y1 = 20
    return y1
num()
print(y1)
"""

