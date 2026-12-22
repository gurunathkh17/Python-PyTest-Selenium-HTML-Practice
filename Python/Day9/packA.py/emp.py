class Employee:
    def __init__(self,eid,ename,sal):
        self.eid=eid
        self.ename=ename
        self.sal=sal
    def displayEmp(self):
            print(f"{self.eid}, {self.ename}, {self.sal}")
