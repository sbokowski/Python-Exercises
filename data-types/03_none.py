# Python Lesson : The None Value

# In python , None represents the 
# absence of a value 
# 
# This means that a variable exists,  but it cureently # has no
#  value assigned to it.

# Think of None as Pythons way of saying : " There is 
# nothing here ."

# 1. Understanding None

# example : 
# Python

# second_class = None
# print(second_class)

#  output: None 

# 2. . None is different from other values

# This is important. None is not the same as zero,
#  an  #empty string, or False.

# 3. Checking for None
# Python uses the is operator to check whether # something is None.

# Python

user_name = None 
if user_name is None:
    print("No username provide")
    else:
    print(user_name)

#  4. None and Functions
# One important place you will encounter None is
# with functions.

# Example:

def say_goodbye();
   print("Goodbye"!)

 result = say_goodbye()

 print(result)

 #Why?

# Because the function prints "Hello!" but doesn't 
# return anything.

# Python automatically returns None when a function 
# has no return statement.
 # 
