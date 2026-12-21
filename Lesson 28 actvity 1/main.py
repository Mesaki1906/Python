# String Upper case

# Create class
class IOString():

    # constructor to set default value
    def __init__(self):
        self.str1 = ""

    # Function for input from user
    def get_string(self):
        self.str1 = input("Enter a string: ")

    # function to print string in upper case
    def print_sting(self):
        print("Result is : ", self.str1.upper())

# Objecy creation
str1 = IOString()

# Call functions
str1.get_string()
str1.print_sting()
