
#access module1 and module2 from pack1 outside the package1
#Approach1:
import sys
sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/pack1")

# import module1
# import module2

# module1.display()
# module2.show()

#Approach2:
from module1 import *
from module2 import *

display()
show()

