class Employee:

    #Constructing
    def __init__(self):
        print("Employee created.")

    #DESTRUCTION!!!
    def __del__(self):
        print("Destructor called, employee deleted. :( ")

obj = Employee()
del obj