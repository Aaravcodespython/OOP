class Student ():
    def __init__(self,firstname,secondname,age,form,room,school,score,house):
        self.firstname = firstname
        self.secondname = secondname
        self.age = age
        self.form = form
        self.room = room
        self.school = school
        self.score = score
        self.house = house
        
    def show_student_info(self):
        print(f"Hey, My name is {self.firstname} {self.secondname}. I am {self.age} years old, my form is {self.form} and my room is {self.room}. My school is {self.school}, my score is {self.score} and my house is {self.house}.")


s1 = Student("Tom","Guy","13","8M","W10","Random School","68.5%","Wind")

s1.show_student_info()
      
