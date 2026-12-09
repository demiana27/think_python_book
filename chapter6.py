#6.12.1

def absolute_value_wrong(x):
    if x < 0:
        return -x
    if x > 0:
        return x
# i Think in this function the wrong is :
#       if 0 what will be happen ??-> None 
#       no wirting the calling function to printing it 
#       no else statement to handle the case when x is 0 or any thing else than postive or negative number   
print(absolute_value_wrong(0))
print(absolute_value_wrong(3))
print(absolute_value_wrong(-2))

def absolute_value_extra_return(x):
    if x < 0:
        return -x
    else:
        return x
    return 'This is dead code.'# yes this the wrong code because this line will never be executed since the function will return before reaching this line

def is_divisible(x, y):
    if x % y == 0:
        return True
    else:
        return False
print(is_divisible(10, 2))

#we can do it better by using the following code
def is_divisible_by_me(x, y):
    return x % y == 0
print(is_divisible_by_me(10, 2))
#6.12.2

import math

def hypot(a, b):
    a_squared = a ** 2
    b_squared = b ** 2
    sum_squared = a_squared + b_squared
    result = math.sqrt(sum_squared)
    return result

print(hypot(3, 4))