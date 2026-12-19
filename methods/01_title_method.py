
# Lets practice Python's .title() method. This is a
# useful beginner exercise because you'll use it when working with 
# names, user input, and text.
# using some_name.title()
customer_name = "ada lovelace"
print(customer_name.title())

# another example
palace = "kung fu palace"
print(palace.title())

secret = "get my secret"
print(secret.title())

address = "north one avenue"
print(address.title())

actor = "jim bob norton"
print(actor.title())

get_name = "henry smith"
print(get_name.title())

# Exercise user input 
my_name = "shaun bokowski"
my_name = input("Can you get our luggage at airport. ")
print("Thank you ,  , " + my_name.title())

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

full_name = first_name.title() + " " + last_name.title()

print("Your full name is:", full_name)
