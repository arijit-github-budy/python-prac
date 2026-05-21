# abc = 10/2
# bca=45j
# asci=ord("A")
# uni=chr(65)
# convert = bool(float("-inf"))
# floor_div = 10//3
# print(type(abc))
# print(abc)
# print(type(bca))
# print(bca)
# print(type(asci))
# print(asci)
# print(type(uni))
# print(uni)
# print(type(convert))
# print(convert)
# print(type(floor_div))
# print(floor_div)

# price = 49.99009
# text = f"Only {price:.2f} rupees"
# print(text)

# def greet(name):
#     '''This function greets the user by their name'''
#     return f"Hello, {name}"

# print(greet("Arijit Roy"))
# print(greet.__doc__)

# a = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# for i in a:
#     if i=='L':
#         break
#     print(i)

## using start arg you can set index number as your wish
# marks = [12,56,32,98,12,45,14,89]

# for index, mark in enumerate(marks, start=2):
#     print(index, mark)

# lists = [10, 30, 20, 40, 50]

# lists.append(60)

# lists.insert(5, 50.5)

# lists.extend([70, 80, 90, 100, 98])

# # lists.remove(3)

# print(lists.pop(lists.index(40)))

# print(lists.count(30))

# # lists.sort()

# # lists.sort(reverse=True)

# print(lists.index(60))

# lists.reverse()

# new_lists = lists.copy()

# new_lists.append(70)

# print(lists)
# print(new_lists)

# new_lists.clear()

# print(new_lists)
# print(lists)

# largest = lists[0]

# for i in lists:
#     if i > largest:
#         largest = i

# print("Largest number in the list is:", largest)

# # print(lists)
# one_list = [96,100, 90, 80, 70, 60, 50, 40, 30, 20, 10]
# first_largest = float('-inf')
# second_largest = float('-inf')

# for i in one_list:
#     if (i > first_largest):
#         second_largest = first_largest
#         first_largest = i
#     elif (i > second_largest and i != first_largest):
#         second_largest = i

# print("First largest number in the list is:", first_largest)
# print("Second largest number in the list is:", second_largest)


# # destructuring assignment in python
# tuple1 = (10, 80, 90, 100, 70, 60, 50, 40, 30, 20, 10)

# # a, b, c, d, e, f, g, h, i, j, k = tuple1

# a, b, c, d, e, f, g, h, i, j, k  = lists

# print(a)
# print(b)
# print(c)
# print(d)
# print(e)
# print(f)
# print(g)
# print(h)
# print(i)
# print(j)
# print(k)

# print(tuple1.count(10))
# print(tuple1.index(90))

# sets = {85, 90, 95, 100, 80, 70, 60, 50, 40, 30, 20, 10}

# sets.add(75)

# sets.update({65, 55, 45})

# sets.remove(30)

# sets.discard(200) # discard method does not raise an error if the element is not found in the set

# # print(sets.pop())

# # sets.clear()

# # print(sets)


# set_one = {10, 20, 30, 40, 50}
# set_two = {40, 50, 60, 70, 80}

# cities = { "Toko", "Madrid", "Berlin", "Delhi" }
# cities2 = { "Seol", "Kabul" }

# print(cities.issuperset(cities))
# print(cities2.issuperset(cities))
# print(cities.issubset(cities2))
# print(cities2.issubset(cities))

# # print(cities.remove("ncghfj")) // Throws error
# print(cities.discard("kdhvujb")) #Never Throws error
# print(cities.discard("Toko"))

# print(cities.pop()) 
# print(cities)
# del cities  # delete set
# #print(set_one.isdisjoint(set_two))

# # print(set_one.union(set_two))
# # print(set_one | set_two)

# # print(set_one.intersection(set_two))
# # print(set_one & set_two)

# # print(set_one.difference(set_two))
# # print(set_one - set_two)

# # print(set_two.difference(set_one))
# # print(set_two - set_one)

# # print(set_one.symmetric_difference(set_two))
# # print(set_one ^ set_two)

# # operation and update
# # set_one -= set_two
# # print(set_one)

# # clear, copy, get, items, keys, pop, popitem, setdefault, update, values, fromvalues, fromkeys

# dicts = {"name": "John", "age": 30, "city": "New York"}

# dicts["age"] = 31
# dicts["country"] = "USA"

# # print(dicts)

# copy_dicts = dicts.copy()
# copy_dicts["name"] = "Jane"
# # print(dicts)
# # print(copy_dicts)

# print(dicts.get("name"))
# print(dicts.get("gender", "Not found"))

# print(type(dicts.keys()), dicts.keys())
# print(type(dicts.items()), dicts.items())
# print(type(dicts.values()), dicts.values())

# for key in dicts:
#     print(key, dicts[key])

# # print only keys
# for key in dicts.keys():
#     print(key)

# # print only items in the form of key-value pairs
# for key, value in dicts.items():
#     print(key, value)

# # print only values
# for value in dicts.values():
#     print(value)

# print(dicts.pop("age"))
# print(dicts)

# print(dicts.popitem()) # removes the last inserted item
# print(dicts)

# fruits = ["apple", "banana", "orange"]
# default_value = 0
# print(dicts.fromkeys(fruits, default_value)) # creates a new dictionary with the given keys and values

# keys = ["name", "age", "city"]
# values = ["Alice", 25, "Los Angeles"]

# print(dict(zip(keys, values))) # creates a new dictionary by zipping the keys and values together

# dicts.clear()
# print(dicts)

# try:
#     result = 10 / 0
#     print(result)
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# except Exception as e:
#     print("An error occurred:", e)
# finally:
#     print("This will always be executed")

# input = int(input("Enter any value between 5 and 9"))

# ## Raise custom error
# if(input < 5 or input > 9):
#     raise ValueError("Value should be between 5 and 9")

# text = "Python Is a Fun"
# msg = "   Hello World   "
# data = "apple,bannana,cherry"
# words = ["I", "Love", "Python"]
# print(text.upper())
# print(text.title())
# print(text.capitalize)
# print(text.lower())
# print(text.count("s"))
# print(text.find("n"))
# print(text.startswith("py"))
# print(text.endswith("fun"))
# print(msg.strip())
# print(msg.lstrip())
# print(msg.rstrip())
# print(msg.replace("World", "Python"))
# print(data.split(","))
# print(" ".join(words))
# print(text.istitle())
# print(text.swapcase())

# print(text[-3:-1])

# x = int(input("Enter the value of x: "))

# match x:
#     case 0:
#         print("x is zero")
#     case 4:
#         print("x is 4")
#     case _ if x != 90:
#         print(x, "is not 90")
#     case _ if x != 80:
#         print(x, "is not 80")
#     case _:
#         print(x)

## Create virtual environment

# python -m venv folder-name

# venv\Scripts\activate.bat // Bash
# venv\Scripts\Activate.ps1 // Powershell

# deactivate // Out

# import MyLib as mylib

# mylib.greetings("Arijit Roy")

# f = open("requirements.txt", "r")

# text = f.read()

# print(text)

# f.close()

# f = open("sample.txt", "w")

# f.write("I am a disco dancer")

# f.close()

# f = open("sample.txt", "a")

# f.write("\nI am macho man")

# f.close()

# with open("sample.txt", "a") as f:

#     f.write("\n\nI am super man")


# lines = ["I am good\n", "I am devil\n", "Sometimes need to evil"]

# with open("sample.txt", "w") as f:
#     f.writelines(lines)
#     f.truncate(5) # Trancate 5 character then add

# with open("sample.txt", "r") as f:
#     for line in f.readlines():
#         print(line)
#         if not line:
#             print("tata bye bye good bye gaya")
#             break

# with open("sample.txt", "r") as f:
#     f.seek(15) ## Start read after 10 character


#     data = f.read(5) ## Read 5 character after 10 character
#     print(data)

#     print(f.tell()) ## Current position at character


## Without walrus operator
# foods = list()

# while True:
#     food = input("Enter fruit name: ")
#     if(str(food).lower() == "quit"):
#         break
#     foods.append(str(food).capitalize())

# print(foods)

## With walrus
# foods = list()

# while (food := input("Enter fruit name:").lower()) != "quit":
#     foods.append(str(food).capitalize())

# print(foods)

## Shutil
# import shutil
# import os

# shutil.copy('main.py', 'main2.py')
# shutil.copytree("./venvv-vb", "my-venvv")
# shutil.move("./venvv-vb", "new-fold")
# shutil.move("./venvv-vb/requirements.txt", "new-fold")
# shutil.rmtree("new-fold")
# os.remove('new-fold/requirements.txt')


## Requests
# import requests

# url = "https://jsonplaceholder.typicode.com/posts"

# data = {
#     "title": "Amit kumar",
#     "body": "I am a bad boy",
#     "userId": 13
# }

# headers = {
#     'Content-type': 'application/json;charset=UTF-8'
# }

# response = requests.get(url, headers=headers)
# print(response.text)

## Generator
# def my_generator(num=100):
#     for i in range(num + 1):
#         yield i

# gen = my_generator()

# while (res := next(gen)) <= 20:
#     if( res % 2 == 0):
#         print(res)

## Memorization
# from functools import lru_cache
# import time

# @lru_cache(maxsize=None)
# def calc(num):
#     return num * 5

# print(calc(20))
# time.sleep(5)
# print(calc(2))
# time.sleep(2)
# print(calc(6))

# ## Same recomputation - get from lru cache
# print(calc(20))
# print(calc(2))
# print(calc(6))

## Regular expression
# import re

# pattern = "Cyclone"
# text = "Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an Cyclone unknown printer took a galley of type and scrambled it to make a type specimen book. It has survived not only five centuries Hyclone, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s with the release of Letraset sheets containing Dyclone Lorem Ipsum passages, and more recently with desktop publishing software like Aldus PageMaker including versions of Lorem Ipsum."

# match = re.search(pattern, text) 
# print(match)

# matchAll = re.finditer(pattern, text) 
# for item in matchAll:
#     print(item)

## Async IO concurrent task
import time
import asyncio

## ## Perform task one by one not parellaly
# async def function1():
#     await asyncio.sleep(2)
#     print("func 1")

# async def function2():
#     await asyncio.sleep(1)
#     print("func 2")

# async def function3():
#     await asyncio.sleep(4)
#     print("func 3")

# async def main():
#     first_task = asyncio.create_task(function1())
#     # await function1()
#     await function2()
#     await function3()

# asyncio.run(main())

## ## Perfomr tasl task parallely
# import requests
# def download_image(url, file_name):
#     # Send GET request to the URL
#     response = requests.get(url)
    
#     # Check if request was successful
#     if response.status_code == 200:
#         # Open file in binary write mode
#         with open(file_name, 'wb') as file:
#             # Write content to file
#             file.write(response.content)
#         return True
#     return False

# # Example usage
# image_url = "https://instagram.com/favicon.ico"
# file_name = "downloaded_image.ico"

# async def function1():
#     print("func 1")
#     return await asyncio.to_thread(
#         download_image,
#         "https://4kwallpapers.com/images/walls/thumbs_3t/26286.jpg",
#         'img1.ico'
#     )

# async def function2():
#     print("func 2")
#     return await asyncio.to_thread(
#         download_image,
#         "https://instagram.com/favicon.ico",
#         'img2.ico'
#     )

# async def function3():
#     print("func 3")
#     return await asyncio.to_thread(
#         download_image,
#         "https://instagram.com/favicon.ico",
#         'img3.ico'
#     )
# async def main():
#     ## Normal
#         # await function1(),
#         # await function2(),
#         # await function3()
   
#    ## Parallely
#    gat = await asyncio.gather(
#         function1(),
#         function2(),
#         function3()
#     )
#    print(gat)

# asyncio.run(main())


## Manual Multithreading
# import time
# import threading

# def func(second):
#     print(f"Sleeping for {second} seconds")
#     time.sleep(second)

# ## Normal code
# # func(4)
# # func(2)
# # func(1)

# ## Same code using thread
# time1 = time.perf_counter()
# t1 = threading.Thread(target=func, args=[4])
# t2 = threading.Thread(target=func, args=[2])
# t3 = threading.Thread(target=func, args=[1])

# t1.start() ## Only start
# t2.start() ## Only start
# t3.start() ## Only start

# t1.join() ## Wait until finish
# t2.join() ## Wait until finish
# t3.join() ## Wait until finish

# time2 = time.perf_counter()

# print(time1 - time2)

## Concurrent thread pool- simplified version
# import requests
# from concurrent.futures  import ThreadPoolExecutor

# urls = [
#     "https://instagram.com/favicon.ico",
#     "https://github.com/favicon.ico",
#     "https://google.com/favicon.ico"
# ]

# def download(url):
#     response = requests.get(url)

#     file_name = url.split("//")[1].split(".")[0] + '.ico'

#     with open(file_name, "wb") as file:
#         file.write(response.content)

#     return f"{file_name} downloaded"

# with ThreadPoolExecutor(max_workers=3) as executor:
#     results = executor.map(download, urls)

#     for result in results:
#         print(result)

## Multi processing 

# import requests
# import multiprocessing
# import random

# urls = [
#     "https://picsum.photos/id/237/5000/3000",
#     "https://picsum.photos/seed/picsum/5000/3000",
#     "https://picsum.photos/id/1060/5000/3000?blur=2"
# ]

# def downloadFile(url, name):
#     print(f"Started downloading {name}")
#     response = requests.get(url)
#     file_name = f"image_{name}.jpg"
#     with open(f"images/{file_name}", "wb") as file:
#         file.write(response.content)

#     print(f"Finsihed downloading {name}")
#     return f"{file_name} downloaded"


# if __name__ == "__main__":
#     pros = []

#     for i in range(50):
#         rand = random.randint(0,2)
#         p = multiprocessing.Process(target=downloadFile, args=[urls[rand], i])
#         p.start()
#         pros.append(p)

#     for pro in pros:
#         pro.join()

#     print("All downloads completed")


## Process Pool Executor
## Download resource parallely
import requests
import random
from concurrent.futures import ProcessPoolExecutor

urls = [
    "https://picsum.photos/id/237/5000/3000",
    "https://picsum.photos/seed/picsum/5000/3000",
    "https://picsum.photos/id/1060/5000/3000?blur=2"
]

def downloadFile(url, name):

    print(f"Started downloading {name}")

    response = requests.get(url)

    file_name = f"image_{name}.jpg"

    with open(f"images/{file_name}", "wb") as file:
        file.write(response.content)

    print(f"Finished downloading {name}")



if __name__ == "__main__":

    names = range(50)
    rand = random.randint(0,2)

    tasks = [ urls[rand] for i in range(50)]

    with ProcessPoolExecutor(max_workers=3) as executor:

        results = executor.map(
            downloadFile,
            tasks,
            names
        )

        for result in results:
            print(result)