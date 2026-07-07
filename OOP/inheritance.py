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

class Student (Person):
    def __init__(self, firstname, secondname, age, form, room, school, score, house, year):
        super().__init__(firstname, secondname, age)
        self.form = form
        self.room = room
        self.school = school
        self.score = score
        self.house = house
        self.year = year

    def showstudentinfo(self):
        super().showdetail()
        print(f"my school is {self.school}, my score is {self.score}, my room is {self.room}, I am in Year {self.year}, my form is {self.form} and my house is {self.house}.")

e1 = Employee("Bob", "Jow", 30.125, "Factory of stuff", 1.5, "secondary manager")
s1 = Student("Bobby", "Jowy", "9.0625", "4.5AA", "WEWEWEWE1", "Educational information or something in a random building that the building could've been anything else but it became this and the information you might not use in the future", "80.800320 and 32", "Oaklanfirenaifireartater","4.5")
e2 = Employee("","","","","","")
s2 = Student("","","","","","","","","")

e1.showemployeeinfo()
s1.showstudentinfo()
e2.showemployeeinfo()
s2.showstudentinfo()
