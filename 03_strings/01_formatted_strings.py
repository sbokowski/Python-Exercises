#-Python Lesson: Formatted Strings (f-strings)
# Formatted strings, also called f-strings, allow you to place 
# variables directly inside a string.

#They make displaying information in Python much easier.
# 1. What is an f-string?
# Normally, you might combine text and variables like this:
job_type = "Web dev"
experience = 5
print("You're into " + job_type)
print("I have " + str(experience) + " of tutorial ")
print("We had " + str(experience) + " years of coding")
#
name = "Shaun"
age = 35

print("My name is " + name)
print("I am " + str(age) + " years old")

#Notice we need str(age) to convert the number into a 
# string

# Using curly braces 
# the curly braces {} tell python where to insert a variable

first = "Barbara"
last = "Wicket"
formatted = f"First Name: {first} , Last Name: {last}"
print(formatted)
