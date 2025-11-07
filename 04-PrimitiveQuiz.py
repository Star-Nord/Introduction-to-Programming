answer = input("What is the capital of France? ")
if answer.lower().strip() == "paris": #I lowercase and strip the input to ensure correct comparison
    print("Correct! Paris is the capital of France.")
else:
    print("Wrong answer. The capital of France is Paris.")

# Advanced Requirements
print("European Capitals Quiz:")
score = 0 #This is how I keep track of the user's score

# Define each country as a variable with the capital as the value
france = "paris"
germany = "berlin"
poland = "warsaw"
finland = "helsinki"
britain = "london"
scotland = "edinburgh"
croatia = "zagreb"
norway = "oslo"
portugal = "lisbon"
spain = "madrid"

answer = input("What is the capital of France? ")
if answer.lower().strip() == france: #I use if else statements to check each answer
    print("Correct!")
    score += 1 #If the answer is correct, I increase the score by 1
else:
    print(f"Wrong. The capital of France is Paris.")

answer = input("What is the capital of Germany? ") #I repeat the same structure for each country
if answer.lower().strip() == germany:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Germany is Berlin.")

answer = input("What is the capital of Poland? ")
if answer.lower().strip() == poland:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Poland is Warsaw.")

answer = input("What is the capital of Finland? ")
if answer.lower().strip() == finland:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Finland is Helsinki.")

answer = input("What is the capital of Britain? ")
if answer.lower().strip() == britain:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Britain is London.")

answer = input("What is the capital of Scotland? ")
if answer.lower().strip() == scotland:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Scotland is Edinburgh.")

answer = input("What is the capital of Croatia? ")
if answer.lower().strip() == croatia:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Croatia is Zagreb.")

answer = input("What is the capital of Norway? ")
if answer.lower().strip() == norway:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Norway is Oslo.")

answer = input("What is the capital of Portugal? ")
if answer.lower().strip() == portugal:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Portugal is Lisbon.")

answer = input("What is the capital of Spain? ")
if answer.lower().strip() == spain:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. The capital of Spain is Madrid.")

print(f"\nYour score: {score} out of 10") #Finally, I print the user's total score out of 10