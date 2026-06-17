class PTITStudents:
    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        
        
    @property
    def gpa(self):
        return self.gpa
    
    
    def say_hi(self):
        print(f"Tôi là {self.name}, tôi chào cả lớp nha!")
        
    def rank(self):
        if self.gpa > 3.6:
            print("Xếp loại: Xuất sắc")
        elif self.gpa > 3.2:
            print("Xếp loại: Giỏi")
        elif self.gpa > 3.0:
            print("Xếp loại: Khá")
        else:
            print("Xếp loại: Trung bình")
    

student_rikkei = PTITStudents("Hai", 4.0)
student_tuxa = PTITStudents("Thang", 3.6)
student_chinhquy = PTITStudents("Hao", 3.5)

# print(student_rikkei.name, student_rikkei.gpa)
student_rikkei.say_hi()
student_rikkei.rank()
student_chinhquy.say_hi()
student_chinhquy.rank()
student_tuxa.say_hi()
student_chinhquy.rank()
