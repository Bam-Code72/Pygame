class student:
    def __init__(self,age,height,name,fav_sub):
        self.age=age
        self.height=height
        self.name=name
        self.fav_sub=fav_sub
    def properties(self):
        self.age=int(input("What is your age?:"))
        self.height=int(input("What is your height in cm?:"))
        self.name=input("What is your name?:")
        self.fav_sub=input("What is your favourite subject?:")
    def display(self):
        print(self.age)
        print(self.height)
        print(self.name)
        print(self.fav_sub)
    def Average_mark(self):
        mark1=int(input("What was your mark in subject 1?:"))
        mark2=int(input("What was your mark in subject 2?:"))
        mark3=int(input("What was your mark in subject 3?:"))
        average=(mark1+mark2+mark3)//3
        print("Your average mark in all subjects is: "+str(average))
# object creation
student1=student(8,190,"Jake","Maths")
student2=student(11,140,"David","Geography")
student1.display()
student2.display()
student1.Average_mark()
student2.Average_mark()
student1.properties()
student2.properties()
student1.display()
student2.display()