""" class class_name :
    
    constractor :
    def __init__ (parameter1,parameter2):
        self.variable_1=variable_1
        self.variable_2=variable_2 --> self = this
      
object_name=class_name(variable1,variable2)

print(object_name.variable1,object_name.variable2) 

"""

class student_info :
    def __init__ (self,name,id,cgpa,position,salary):
        self.name=name
        self.id=id
        self.cgpa=cgpa
        self.postion=position
        self.salary=salary
        
student_01=student_info("Sanjana Farhin Astha","0112420212",4.00,"1st",12000)
student_02=student_info("Abu Huraira Rahi","0112420204",4.00,"1st",24000)

print(
    f"1st student's info:\nStudent Name: {student_01.name}\nID: {student_01.id}\nCGPA: {student_01.cgpa}\nPostion: {student_01.postion}\nBalance: {student_01.salary} "
)


print(
    f"2nd student's info:\nStudent Name: {student_02.name}\nID: {student_02.id}\nCGPA: {student_02.cgpa}\nPostion: {student_02.postion}\nBalance: {student_02.salary} "
)
        