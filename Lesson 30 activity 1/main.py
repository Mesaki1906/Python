# Keep it private

# Class creation
class myClass:

    # Private variable
    __privateVar = 27;

    # Private method
    def __privMeth(self):
        print("Im Inside class myClass")

    # Function to print value of private varibable
    def hello(self):
        print("Private Variable Value: ",myClass.__privateVar)

# Object creation and method call
foo = myClass()
foo.hello()
foo.__privMeth
