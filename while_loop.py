# username = input("enter your username : ")

# while username != "deepak":
#     print("usernot found : ")
#     username = input("enter your corret user name : ")  
# print(f"helo {username} ")
   
  
# x =   0
# while x < 5:
#     print(x)
#     x = x + 1

# print(f'x = {x}')
list =[]
food = input("enter your food which you like ")
while not food == "q":
    print(f'you like {food}')
    list.append(food)
    food = input("would you like more if u want so enter your food else :q ")
print("by thanks for shoping your list is  ready " )

print(list)
  

## fucntion + while loop 
 
# def attempt(n):
#     x=1
#     while x <= n:
#         print(f'your {x} attempt ')
#         x+=1
#     print("done by ")
# attempt(int(input("enter your num")))

# def  count_down(start_num):
#     current=start_num
#     while (current>0):
#         print(current)
#         current-=1
#     print("zero")
# count_down(3)
# def print_range(start, end):
# 	# Loop through the numbers from start to end
# 	n = start
# 	while n <end:
		
# 		print(n)
# 		n+=1

# print_range(1, 5)  # Should print 1 2 3 4 5 (each number on its own line) 
def is_power_of_two(number):
  # This while loop checks if the "number" can be divided by two
  # without leaving a remainder. How can you change the while loop to
  # avoid a Python ZeroDivisionError?
 
  while number % 2 == 0:
    number = number / 2
  # If after dividing by 2 "number" equals 1, then "number" is a power
  # of 2.
  if number == 1:
    return True
  return False
  
# Calls to the function
print(is_power_of_two(0)) # Should be False
print(is_power_of_two(1)) # Should be True
print(is_power_of_two(8)) # Should be True
print(is_power_of_two(9)) # Should be False