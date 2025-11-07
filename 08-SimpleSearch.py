names = ["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"]

search_for = "Sam"

if search_for in names:
    print(f"{search_for} found in the list.")
else:
    print(f"{search_for} not found in the list.")

#Optional Requirements
names = ["saif", "adeeb", "alfeyo", "miguel", "josh", "sam", "zayyan", "christina", "ernest", "derrick"] #I create a list of names in lowercase to make the search case-insensitive

search = input("Enter name to search:")
if search.strip().lower() in names: #I convert the user's input to lowercase and remove extra spaces before searching
    print(f"{search.capitalize()} found in the list.") #I capitalize the name in the output
else:
    print(f"{search} not found.")