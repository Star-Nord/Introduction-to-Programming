password = "12345"  #stored as string because input() returns a string

answer = input("Enter Password:")
while answer != password: #I use a while loop to repeat the prompt until the correct password is entered
    if answer != password:
        print("Incorrect Password.")
        answer = input("Enter Password:")

print("Access Granted.")

#Optional Requirements
password = "12345"

for attempts_left in range(5, 0, -1): #I use a for loop with a range that decreases every iteration to give the user 5 attempts
    answer = input("Enter Password: ")
    if answer == password: #This if-else statment checks if the password is correct
        print("Access Granted.")
        break
    else:
        if attempts_left > 1: #This nested if-else statment checks if attempts are greater than 1 before printing remaining attempts
            print(f"Incorrect Password. You have {attempts_left} attempts remaining.") #Informs user of remaining attempts by using the loop variable
        else:
            print("Maximum attempts reached. Authorities have been alerted.")