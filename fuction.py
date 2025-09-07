# #simple fuction of addtion 
# # def sum():
# #     a=12
# #     b=23
# #     add=a+b
# #     print(add)
# # sum()


# #now fution with arguements
# # def sum(a,b):
# #     print(a+b)
    
# # sum(12, 133)


# def convert_distance(km):
#     m = km * 1000
#     return m
# print(convert_distance(1)) # Output: 1000
# # 1) Complete the code to return the result of the conversion
# def convert_distance(km):
#     m = km * 1000  # exactly 1000 meters in 1 kilometer
#     return m


# # Do not indent any of the following lines of code as they are
# # meant to be located outside of the function above

# my_trip_kilometers = 55

# # 2) Convert my_trip_kilometers to meters by calling the function above
# my_trip_meters = convert_distance(my_trip_kilometers)

# # 3) Fill in the blank to print the result of converting my_trip_kilometers
# print("The distance in meters is " + str(my_trip_meters))
# def hint_username(username):
#     if len(username) < 3:
#         return ("Invalid username. Must be at least 3 characters long")
# print(hint_username("de"))  
# 
# 
# 
# def greeting(name):
#   if name== "Taylor":
#     return "Welcome back Taylor!"
#   else:
#     return "Hello there, " + name

# print(greeting("Taylor"))
# print(greeting("John")) 
# number= 10       
# if number > 11: 
#   print(0)
# elif number != 10:
#   print(1)
# elif number >= 20 or number < 12:
#   print(2)
# else:
#   print(3)
def sum(x, y):
        return(x+y)
print(sum(sum(1,2), sum(3,4)))