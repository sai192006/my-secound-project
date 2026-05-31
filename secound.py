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