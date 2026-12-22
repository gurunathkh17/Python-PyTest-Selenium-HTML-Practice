# import sys
# sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/pack1")
# sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/package1.py/package2.py")

# import module1
# module1.display()

# import module2
# module2.show()

#Approach2:
import sys
sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/pack1")
sys.path.append("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/Day9/package1.py/package2.py")

from module1 import *
from module2 import *
display()
show()
