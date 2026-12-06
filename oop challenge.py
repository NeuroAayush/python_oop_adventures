class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def show_info(self):
        print("name:",self.name,"age:",self.age)


my_student = student("aayush",20)
my_student.show_info()