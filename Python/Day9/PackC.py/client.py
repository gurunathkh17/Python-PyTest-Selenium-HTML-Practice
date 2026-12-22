# import sys
# sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/packA.py")
# sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/packB.py")
# import emp
# empobj=emp.Employee(12,"Guru",150000)
# empobj.displayEmp()


# import stu
# stuobj=stu.Student(11,"Don",'A')
# stuobj.displayStu()

#Approach2:
import sys
sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/packA.py")
sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/packB.py")

from emp import *
empobj=Employee(401584,"Guru",150000)
empobj.displayEmp()


from stu import *
stuobj=Student(11,"Don",'A')
stuobj.displayStu()
