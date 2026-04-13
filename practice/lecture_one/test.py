#test = int(input("test:"))
#cal = print(round(test / 2,2))
my_list = [20,29,39,47,26,74,8]
print(my_list[1])

print(my_list[-1])

my_list[0] = 3
len(my_list)
print(my_list)

people_list = ["Eric","Adil","Jeff"]
(people_list[0:2])
print(people_list[1:2])

my_list.append(100)
my_list.insert(2,1000)
my_list.remove(8) # remove element 8
my_list.pop(0) # remove index 0
my_list.sort() # from the least to the larget

my_set =  { 1,2,3,4,5,6,7} # unique value even have duplicated values
print(my_set)
print(len(my_set))

for x in my_set :
    print(x)  # not ordered in memory

my_set.discard(3) #remove 3 element
print(my_set)
my_set.clear()
my_set.add(6)
my_set.update([7,8]) # add two element at the end

my_tuple = (1,2,3,4,5) # can not update or modify the data, the tuple is unchangable
print(my_tuple[1]) 

zoo = ["a","b","c","d","e"]
zoo.pop(3) # remove 3rd index element
zoo.append("f")
zoo.pop(0)
print(zoo)
print(zoo[0:3])

"""
Boolean and operators
"""
like_coffee = True
likt_tea = False

favorite_food = "Pizza"
favorite_number = 32
print(type(like_coffee))
print(1 == 2)
print(1 != 2)
print(1 > 2)
print(1 < 2)
print(1 <= 2)
print(1 >= 2)

# logical operators
print(1 > 3 and 5 < 7)
print(1 > 3 or 5 < 7)
print(not(1 == 1))

# flow control =

x = 1
if x > 1:
    print("x is greater than 1")
else :
    print("x is not greater than 1")

print("outside of statement")

hour = 23
if hour < 15:
    print("good morning")
elif 16 <= hour < 20:
    print("good afternoon")
else :
    print("good night")



"""
for while loops
"""

my_list =  [1,2,3,4,5]

# print(my_list[0])
sum = 0
for x in my_list:
    sum += x
    print(x)
print(sum)

for x in range(3,6):
    print(x)

my_list = ["Monday","Tuesday","Wednesday","Thursday"]
for x in my_list:
    print(f"happy  {x}")

i = 0
while i < 5:
    i += 1
    if i == 3:
        continue
    print(i)
    if i == 4:
        break
else :
    print("i is now larger or equal to 5")

my_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
i = 0
while i < 3:
    for day in my_list:
        if day == "Monday":
            print("---------")
            continue
        print(day)
    i+=1

"""
dictionaries
"""
user_dictionary = {
    'username':'codingwithR',
    'name':'Eric',
    'age':32
}

user_dictionary["married"] = True
print(user_dictionary.get("username"))

#user_dictionary.pop("age")
#print(user_dictionary)
#user_dictionary.clear()
#del user_dictionary

for x,y in user_dictionary.items():
    print(x,y)

user_dictionary2 = user_dictionary
user_dictionary2.pop("age")
print(user_dictionary) # the remove of age also works in original dictionary

# to fix 
user_dictionary2 = user_dictionary.copy()

my_vehicle = {
    "model": "Ford",
    "make": "Explorer",
    "year": 2018,
    "mileage": 40000
}

for x,y in my_vehicle.items():
    print(x,y)

vehicle2 = my_vehicle.copy()
vehicle2["number_of_tires"] = 4
vehicle2.pop("mileage")
for x in vehicle2:
    print(x)


"""
functions
"""

print("hello and welcome to functions !")

def my_function():
    print("inside my_functions")

my_function()

def print_my_name(name):
    print(f"Hello {name}")

print_my_name("Eric")

def print_my_name(first_name,last_name):
    print(f"Hello {first_name} {last_name}")

print_my_name("Steve","Jobs")

def print_color_red():
    color = "Red"
    print(color)

color = "Blue"
print(color)
print_color_red()

def print_numbers(highest_number, lowest_number):
    print(highest_number)
    print(lowest_number)

print_numbers(lowest_number=3,highest_number=10)

def multiply_number(a,b):
    return a * b
solution = multiply_number(10,6)
print(solution)

def print_list(list_of_n):
    for x in list_of_n:
        print(x)

number_list = [1,2,3]
print_list(number_list)

def buy_item(cost_of_item):
    return cost_of_item + add_tax_to_item(cost_of_item)

def add_tax_to_item(cost):
    current_rate = .03
    return cost * current_rate

final_cost = buy_item(50)
print(final_cost)

def dic(first_name, last_name, age):
    return {
        "first_name":first_name,
        "last_name":last_name,
        "age":age
    }

homework_assignment_grades = {
    'homework_1' : 85,
    'homework_3' : 81,
    'homework_2' : 100
}
import practice.lecture_one.grades_average as grade_service

grade_service.calculate_homework(homework_assignment_grades)
