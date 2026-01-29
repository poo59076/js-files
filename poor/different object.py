1.
my_string = "Hello, World!"
print(my_string.upper())

2.
my_list = [1, 2, 3, 4, 5]
print(my_list[2])

3.
my_dict = {"name": "Alice", "age": 30}
print(my_dict["name"])

4.
my_tuple = (10, 20, 30)
print(my_tuple[1])

5.
my_set = {1, 2, 3, 4}
print(2 in my_set)

6.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person_obj = Person("Bob", 25)
print(person_obj.name)

7.
with open("example.txt", "w") as file_obj:
    file_obj.write("Hello!")

8.
from datetime import datetime
date_obj = datetime.now()
print(date_obj.year)

9.
import json
data = {"key": "value"}
json_obj = json.dumps(data)
print(json_obj)

10
def greet(name):
    return f"Hello, {name}!"

func_obj = greet
print(func_obj("Charlie"))  
