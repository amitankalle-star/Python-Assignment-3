	Def fun():
	         x=10
	         print(x)
	Fun()
	Print(x)


#Output:
# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 3>python "Q3-Output Prediction.py"
#  File "C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 3\Q3-Output Prediction.py", line 1
#        Def fun():
#    ^
# IndentationError: unexpected indent

# Python is strictly case-sensitive, meaning keywords and function names must use exact lowercase letters:
# 1. Def must be lowercase def.
# 2. Fun() does not match fun().
# 3. Print(x) must be lowercase print(x).
# Because Def is not a valid Python keyword, the program stops immediately with a SyntaxError.