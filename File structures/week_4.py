# print("file structure")
# x = 120
# y = 200
# z = 300
# def add(x, y):
#     """This function adds two numbers and a global variable z."""
#     return x + y + z
# print(add(x, y))

# # Add "WELCOME TO PLP ACADEMY" to readme.md
# with open("readme.md", "a", encoding="utf-8", errors="ignore") as file:
#     file.write("WELCOME TO PLP ACADEMY\n")

# # Read and print the contents of readme.md
try:
    with open("readme.md", "r", encoding="utf-8", errors="ignore") as file:
        print(file.read())
except FileNotFoundError:
    print("The file 'readme.md' was not found.")

