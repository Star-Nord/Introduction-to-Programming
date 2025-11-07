def is_even_odd(n):
    return f"{n} is even." if n % 2 == 0 else f"{n} is odd." #Returns whether the number is even or odd

def main():
    s = input("Enter number: ").strip() #Prompt user for input and remove extra spaces
    while not s.isdigit(): #.isdigit() checks if the input is a valid positive integer
        print("That's not a valid number. Try again.")
        s = input("Enter number: ").strip()
    n = int(s) #Here I convert input to an integer
    result = is_even_odd(n) #Call the function and store the result
    print(result)

if __name__ == "__main__":
    main() #Ensures main() runs when the script is executed