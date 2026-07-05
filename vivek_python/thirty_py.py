class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks= marks
    
    def print_avg(self):
        total =0
        for val in self.marks:
            total +=val
        print("the average value is equal to =tt",total/3)
s1 =Student("vivek",[98, 87, 98])
print(s1.name, s1.marks)
print(s1.print_avg())