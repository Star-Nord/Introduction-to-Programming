bio = {
    "name": "Syed Saif Karim",
    "hometown": "Madinat Zayed", #First I create a dictionary with the required keys and values
    "age": 23 #I define the age as an integer as the exercise specifies
    }
print(f"{bio['name']}\n{bio['hometown']}\n{bio['age']}") #Then I print each value on a new line by calling the dictionary using its keys

# Advanced Requirements
name = input("Enter full name: ")
hometown = input("Enter hometown: ") #I prompt the user to input their information

age_input = input("Enter age: ").strip()
while not age_input.isdigit(): #I use a while loop to that loops as long as the input is not a digit
    print("Please enter age as a number.")
    age_input = input("Enter age: ").strip()
age = int(age_input) #Once the valid input is given, I convert it to an integer

bio = {"name": name, "hometown": hometown, "age": age} #I create a new dictionary with the user's input
print(f"{bio['name']}\n{bio['hometown']}\n{bio['age']}") #Finally, I print the user's information from the dictionary with each value on a new line