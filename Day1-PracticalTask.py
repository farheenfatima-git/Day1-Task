def display_info(info):
    print("\nUser Information")
    for item in info:
        print(item)


name = input("Enter your name: ")
age = int(input("Enter your age: "))

hobbies = []
num = int(input("How many hobbies do you have? "))

for i in range(num):
    hobby = input(f"Enter hobby {i + 1}: ")
    hobbies.append(hobby)

if age >= 18:
    status = "Adult"
else:
    status = "Minor"

user_info = [
    f"Name: {name}",
    f"Age: {age}",
    f"Status: {status}",
    f"Hobbies: {', '.join(hobbies)}"
]

display_info(user_info)