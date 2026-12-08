# def countdown_by_two(n):
#     if n == 0:
#         print('Blastoff!')
#     else:
#         print(n)
#         countdown_by_two(n-2)
        
# countdown_by_two(10)

# from time import time

# now = time()

# days= now // (24 * 3600)
# now = now % (24 * 3600)
# hours = now // 3600
# now = now % 3600
# minutes = now // 60
# seconds = now % 60

# print (f"Days: {days}, Hours: {hours}, Minutes: {minutes}, Seconds: {seconds}")
# #output 
# #Days: 20794.0, Hours: 19.0, Minutes: 42.0, Seconds: 32.06713652610779


# a = input("Enter the first stick length: ")
# b = input("Enter the second stick length: ")
# c = input("Enter the third stick length: ")

# def is_tringle(a, b, c):
#     if a + b >= c and a + c >= b and b + c >= a:
#         return True
#     else:
#         return False
    
# #print(is_tringle(a, b, c)) 
# ## i write this and expected it will give me the correct answer but actually it doesn't because the input that she takes is string and i need to convert it to int or float so i will do that in the next line so i will convert the input to int and then check if it is a triangle or not
# print(is_tringle(int(a), int(b), int(c)))
# ## true answer : Enter the first stick length: 2
#                 #Enter the second stick length: 3
#                 #Enter the third stick length: 5
#                 #True

#5.14.4
# de recurse(3,0):
#       if n == 0: -> no 
#       so i will go to else statement 
#       recurse(2, 3) 
#           if n == 0: -> no 
#           so i will go to else statement 
#           recurse(1, 5)
#               if n == 0: -> no 
#               so i will go to else statement 
#               recurse(0, 6)
#                   if n == 0: -> yes
#                   print(6)

