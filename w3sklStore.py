# use lists for all types of things: adding/removing elements, easy access etc.
# use tuples to have a collection of data that you want to remain constant and secure as they cannot change
# use sets for checking if certain elements exist as they do not allow dupes
# use dictionaries for storing ordered data with keys and variables

# lambda is used for quick funtions
"""

x = lambda a : a + 10
print(x(5))
adds 10 to the argument

def lambdatest(num1):
   
    return lambda roll: roll + num1
    # returns the actual lambda function
num2 = lambdatest(6)

lambda functions are just anonymous functions

the variable "num2" now holds the lambda function
and assigns the variable "roll" 6


print(num2(7))"""
# this sets the variable "num1" to 7 
# Because roll = 6 and num 1 == 7 6+7 is 13 and is printed


class Test: # a class is a blue print for making objects
    def __init__(self,name,age):
        # self is just a reference to the current instance of a class, used to access variables that belong to the class
        self.name = name 
        self.age = age
    
    def __str__(self):
        return f"{36}({self.age})" # controls what should be returned when the objects are represented as strings
        # it returns the string represntation instead of the memory address
    
    def func(self): # this is a method - a function inside an object
        print("A.",self.name,"B.",self.age)
    
p1 = Test("Xyz",123) # sets the name and age of the object p1 to Xyz and 123
p1.func()  # runs the function
del p1.age  # well, this is obvious
del p1.name
# print(p1.age) causes an error since it doesn't exist (we just deleted it)
# if a class is empty use "pass" to avoid an error
# this is a child class that inherits all the properties and methods from the class "Test"
class TestChild(Test):
 
    # we can use 'pass' to keep all the properties and methods from the parent class
    # if we used 'def __init__(self,name,age):' then this would override the parent class's init function (Test)
    def __init__(self, name, age):
        Test.__init__(self, name, age)
    # however this does the same thing as 'pass' but allows you to add addition properties and methods to the child class
    # super().__init__(self, name, age) does the same thing
# Polymprphism refers to methods/functions/operators with the same name that can be executed on more than one objects or classes.
"""class Jump:
    def __init__(self,name,action):
        self.name = name
        self.action = action

    def perform(self):
        print(self.action)

class Run:
    def __init__(self,name,action):
        self.name = name
        self.action = action

    def perform(self):
        print(self.action)

class Fly:
    def __init__(self,name,action):
        self.name = name
        self.action = action

    def perform(self):
        print(self.action)

Act1 = Jump("Jumper","Jump")
Act2 = Run("Runner","Run")
Act3 = Fly("Flyer","Fly")
for i in (Act1,Act2,Act3):
    i.perform() # calls method for all classes"""

class Vehicle:
  def __init__(self, name, action):
    self.name = name
    self.action = action



  def perform(self):
    print(self.action)

class Jump(Vehicle):
    pass

class Run(Vehicle):
    pass

class Fly(Vehicle):
    def perform(self):
        print("override") # overrides the parent class 'Vehicle' perform function as it is the same name

Act1 = Jump("Jumper","Jump")
Act2 = Run("Runner","Run")
Act3 = Fly("Flyer","Fly")
for i in (Act1,Act2,Act3):
    print(i.name)
    i.perform() # this still works if they are child classes 

# code prioritises variables with the same name in this order Local -> Enclosed (in a function or class) -> Global -> built-in names
def globaltest():
    # 'global x '  because x is in a function it can only be accessed by the function (local) so making it global lets it be accessed by the rest of the code
    #The nonlocal keyword is used to work with variables inside nested functions, it makes the variable belong to the outer function.
    x = 5
    def nonlocaltest():
        nonlocal x # it is not local to the globaltest but it is local to the script
        x = 10 # x is now equal to 10

#import HW as T #- this gets the test module and renames it as 'T'
# Help(T) - returns all the data about the module, including fuctions
# T.greeting("Jonathan") - runs the greeting function from the Test module
# T.person1 - gets the person1 dictionary from the Test module
# dir(T) - gets all the functions and variables from the Test module

# datetime module is used to get dates, check the library. Check https://www.w3schools.com/python/python_datetime.asp
# math module lets you do calculations. Check https://www.w3schools.com/python/python_math.asp
"""The try block lets you test a block of code for errors.
The except block lets you handle the error.
The else block lets you execute code when there is no error.
The finally block lets you execute code, regardless of the result of the try- and except blocks.
These are useful for cleaning up resources"""
try:
    z = 4
    print(z) #tries to print z
   
except:
    print("error") # prints if the try statement has an error
else:
    print("fixed")# prints if the try statement has no error
finally:
    print("the loop is done") # prints when the try- except block is finished
    if not type(z) is int:
        raise TypeError(f"Should be a string, not {type(z)}") # will raise an error is z is an integer
# python lets you format strings, e.g. adding commas to numbers. check https://www.w3schools.com/python/python_string_formatting.asp
# f strings let you format selected parts of a string using {}, you can place things like variables in it
x = f"It is {'Expensive' if z>50 else 'Cheap'}"
print(x)
#x = open("Test.txt","a")  # Opens a file by taking two parameters, filename and mode, returns a file object
# you can also place the directory of a file in the filename parameter to open files from a different location
"""Modes:
"r" - Read - Default value. Opens a file for reading, error if the file does not exist
"a" - Append - Opens a file for appending, creates the file if it does not exist
"w" - Write - Opens a file for writing, creates the file if it does not exist
"x" - Create - Creates the specified file, returns an error if the file exists

These are the two ways the text file can be handled:
"t" - Text - Default value. Text mode
"b" - Binary - Binary mode (e.g. images)

x.write("\nWhat's up!")
x.close() # closes the file, this is done when the file is done being used
x = open("Test.txt","r")"""
"""#print(x.read()) # the read method returns the file contents
#print(x.readline())  returns a line of the code, the first time it is used it returns the first line, then the second and so on...
for i in x: # loops through each line, printing it
    print(i) 
#x.close()
import os # allows you to handle files
filename = x.name # gets the file name

with open("Test.txt", "r") as x, open("Test2.txt", "a") as y:
    for line in x: 
        y.write(line.strip() + "1\n") 

if os.path.exists(filename):# if the file name exists then...
  os.remove(filename) # delete the file, it has to be closed for it to work
else:
  print("The file does not exist") # this means the file does not exist"""

def kwargargs(*args, **kwargs): # * and ** allow unlimited/unexpected arguments 
    for i in args: # args is packed into a tuple, so iterate over
        print(i,end=" ")
    for i in kwargs: #kwargs is always a dictionary, so use the methods to print the key,value pairs
        print(f"{i}: {kwargs.get(i)}")

"""kwargargs("Ose","is","Coding", #arguments need to be in tuple form and dictionary form respectively
            name="Ose",
           age= 15, 
           year= 11)"""

# list comprehensions make lists easier to read and debug
# the formula is[{expression}, for {value} in {iterable} if {condition}]
fruits = ["hi","hello"]
fruits = [fruit.upper() for fruit in fruits if fruit == "hi"]
#print(fruits)

#A match-case statement is an alternative to using many "elif" statements, it is more readable
# It executs code if a value matches a "case"  
# "|" - acts as an "or" operator, "_" - acts as an "else" statement

def Number(number):
    match number:
        case 1 | 0:
            print("has binary num")
        case 2:
            print("2")
        case _:
            print("not 0, 1 or 2")
#Number(1)
# the scope resolution is the order in which the program chooses what variables to use
# Local (such as in a funcion) > Enclosed (such as in a nested funciton) > Global > Built-in
if __name__ == "__main__":
    print(f"We can only run this here!")
# -----------------------------------------------------------------------------

import json
import typing
from PyQt5 import QtCore

#You can parse (convert an input into a structured format) a json string using json.loads() method
jsonstuff = '{"Name": "Ose", "Stuff" : 90}' # json string
pythonstuff = json.loads(jsonstuff) # converts into python format (a dictionary)
# print(type(pythonstuff)) 
# json.dumps() does the opposite of json.loads()
# You can also define the separators, default value is (", ", ": "), which means using a comma and a space to separate each object, and a colon and a space to separate keys from values:
jsonstuff2 = json.dumps(pythonstuff,indent=1,separators=("|", " == "))
print(jsonstuff2)
# check https://www.w3schools.com/python/python_json.asp for what python objects can be converted to json

# learning about apis via bro code video
# api website https://restcountries.com/
import requests

base_url = 'https://restcountries.com/v3.1/name/'



"""def get_info(name,whitelist):
    url = base_url + f"{name}?" + 'fields=name,'
    for i in whitelist:
        url = url + f",{i}"
    print(url)
    response = requests.get(url)
    print(response)
    if response.status_code == 200:
        print("Data retrieved")
        data = response.json()
        return data
    else:
        print(f"failed to retrieve data {response.status_code}")

country = input("enter a country: ")
countryfilter = ""
list = []
while True:
    countryfilter = input("enter some filters: ")
    if countryfilter == ".":
        break
    list.append(countryfilter)

info = get_info(country,list)
print(info)"""

