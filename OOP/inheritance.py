#Creating parent class

class Person ():
    def __init__(self, firstname, secondname, age):
        #creating common properties that all children class needs
        self.firstname = firstname
        self.secondname = secondname
        self.age = age
    #common function
    def showdetail(self):
        print(f"Hey, my name is {self.firstname} {self.secondname}, I am {self.age} years old, ")

#creating Employee as a child class
class Employee (Person): #Person is the parent class and by writing Person in the bracket the computer knows Person is the parent class
    def __init__(self, firstname, secondname, age, company, yoe, position):
        #calling parent class constructor (init function) and initialising first name, second name and age properties
        super().__init__(firstname, secondname, age)
        self.company = company
        self.yoe = yoe
        self.position = position

    def showemployeeinfo(self):
        super().showdetail()
        print(f"my company is {self.company}, I've had {self.yoe} years of experience, my position in work is {self.position}.")

e1 = Employee("Bob", "Jow", 30.125, "Factory of stuff", 1.5, "secondary manager")

e1.showemployeeinfo()
