class Student:
    def __init__(self,sid,sname,grade):
        self.sid=sid
        self.sname=sname
        self.grade=grade
    def displayStu(self):
            print(f"{self.sid}, {self.sname}, {self.grade}")
