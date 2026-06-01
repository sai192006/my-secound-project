first_name = input("enter your first name: ")
last_name = input("enter your last name: ")
full_name = first_name + " " + last_name
is_true = True
age = int(input("Enter your age : "))
user = age >= 18
is_drunk = input("Are you drunk? (yes/no): ")
long_dash = "-" * 20
print(long_dash)
print("User name : ",full_name)
print("The user age is",user)
if is_drunk == "yes":
    print("The user is drunk,so user can't drive")
else:
    print("The user is not drunk,so user can drive")


    """    This code is a simple program that takes user input for their first name, last name, age, and whether they are drunk or not. 
    
    It then combines the first and last name to create a full name, checks if the user is old enough to drive (18 or older), and checks if they are drunk. 
    Finally, it prints out the user's full name, whether they are old enough to drive, and whether they can drive based on their drunkenness."""