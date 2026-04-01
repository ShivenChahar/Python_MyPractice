#_________________________________LIST
# a = [1,2,3,'a','b']
# a.append(5)
# a.insert(1,4)
# a.pop(0)
# print(a.count(3))
# a.reverse()
# a.remove
# a.sort()
# print(a[0:4])
# print(a[-1])
# print(a)
# print(a.sort())
# b = [1,2,3,4,5,8,2,4,5]
# print(b.sort())
# l = [1,2,'Hi','hello']
# print(l[3][2])
#_____________________________TUPLE
# t = (1,2,3,'a','b','c')
# print(t.index('b'))
# t.index('c')
# print(t[-2])
# print(t)

#_________________________________________SET
# s = {1,2,3,3,4,5,6,6,7,'a','a','b'}
# s.add(8)
# s.update([9,10])
# print(s)
# s1 = {1,3,5,6,8,'a'}
# print(s | s1)
# print(s & s1)
# print(s ^ s1)
# print(s - s1)

#_____________________________________DICTIONARY
# d = {
#     'name' : 'Holla',
#     'age' : 21,
#     'town' : 'japan'
# }
# print(d)
# print(d['name'])
# d.update({'town':'jaipur'})
# print(d)
# print(d.keys())
# print(d.values())
# print(d.items())

#___________________________________________SLICING
s = "HelloShivenJi"
# print(s[::-1])
# print(s[::-2])
# print(s[::-3])
# # print(s[1:1:1])
# # print(s[1:1:-1])
# print(s[-1:-5:-1])
# print(s[::])
# print(s[1:5])
# print(s[-2:-7:-2])
# print(5//2)
# s.lower()
# print(s)
# print(s.isupper())

#_________________________________________________COPYING
# a = [[1,2,3],[4,5],[1,[2,3]]]
# b = deepcopy(a)
# b[2][1].append(4)
# print(a)
# print(b)

#_______________________________________WHILE
# i = 1
# while (i < 5) :
#     print(i)
#     i += 1
#_______________________________________PATTERN I
# for i in range(5) :
#     for j in range(5) :
#         if (j == 2) or (i == 2) or (i == j) or (i + j == 4):
#             print("*", end=" ")
#         else :
#             print(" ", end=" ")
#     print()
#

#__________________________________________________MOVE ALL # TO FRONT
# s = "Move#ALl#The#To#Front"

##################Approach-1
# a = (s.split('#'))
# b = "".join(a)
# print(a)
# print(type(s))
# print(type(b))
# print("###" + b)

##################Approach-2
# a = "".join(s.split("#"))
# k = "#" * (len(s) - len(a))
# print(k + a)

##################Approach-3
# a = []
# b = []
# for i in range(0,len(s)):
#     if s[i] == '#':
#         a.append('#')
#     else :
#         b.append(s[i])
# print(a)
# print(b)
# k = "".join(a)+''.join(b)
# print(k)

#########################Approach-4
# count = 0
# x = []
# for ch in s :
#      if ch == "#" :
#          count += 1
#      else :
#          x.append(ch)
# print(('#'*count) + (''.join(x)))

#--------------------------------------Count The Letter in the end
# k = 'aaavvvvbbccce'
# res = []
# count = 1
# for char in range(len(k)):
#     if char < len(k) - 1 and k[char] == k[char + 1] :
#         count += 1
#     else :
#         res.append(k[char]+ str(count))
#         count = 1
# print("".join(res))

#________________________________________________Conversion
# s = "aaAbbBvvVccC"
# print(s.swapcase())
# result = ''
# for i in s:
#     if ('a'<= i <='z') :
#         result += chr(ord(i)-32)
#     else :
#         result += chr(ord(i)+32)
# print(result)

#________________________________________________PatternII
# for i in range(5,0,-1) :
#     for j in range(i) :
#         print("*", end="")
#         # if (j == i + 1) :
#         #     print("*", end=" ")
#         # else :
#         #     print(" ", end=" ")
#     print()
#
#____________________________________________PatternIII
# n = 5
# for i in range(n, 0, -1) :
#     print("*" * i)
# print()
#_________________________________________PATTERN IV
# for i in range(5) :
#     for j in range(i+1) :
#         print("*", end="")
#         if ((i+j)== 1) :
#             print("*", end=" ")
#         else :
#             print(" ", end=" ")
#     print()

# #___________________________________________Ques
# for i in range(3) :
#     for j in range(1,4) :
#         print(i,j)
#################################
# for i in range (5) :
#     for j in range(i + 1) :
#         if (i == 1):
#             print(i,j)
#         else:
#             print('x',end=" ")

#___________________________________________
# name = input("Enter your name: ")
# print ("Shiven", name)

#_______________________________________________ODD OR EVEN
# n = int(input("Enter:"))
# if (n % 2 == 0) :
#     print("The number is even")
# else :
#     print("The number is odd")

#______________________________________________Reverse a num
# ab = 1214
# rev_ab = int(str(ab)[::-1])
# print(rev_ab)

#______________________________________________Palindrome Num
# n = int(input("Enter:"))
# rev_n = int(str(n)[::-1])
# if (n == rev_n):
#     print("It is a Palindrome")
# else:
#     print("Not a Palindrome")
#_______________________________________________II-WAY
# n = int(input("Enter:"))
# num = n
# rev = 0
# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10
#
# if num == rev:
#     print("IS Palindrome")
# else :
#     print("IS Not Palindrome")
#_______________________________________________Prime
# n = int(input("Enter a number: "))
# if n <= 1:
#     print("Non Prime")
# else:
#     for i in range (2,n) :
#         if n % i == 0:
#             print("Not Prime")
#             break
#     else:
#         print("Prime")

#_____________________________________________________

# s = 'abcdefghijkl"

#__________________________________________________OOPS PRACTICE
# class Car:
#     def __init__(self, brand, model, year):
#         self.__CarBrand = brand
#         self.CarModel = model
#         self.ManufactureYear = year
#
#     def fuel_type(self):
#         return "Petrol or Diesel"
#
#     def get_brand(self):
#         return self.__CarBrand
#
# class ElectricCar(Car):
#     def __init__(self, brand, model, year, range):
#         super().__init__(brand, model, year)
#         self.DriveRange = range
#
# car_one = Car("Toyota", "Corolla", 2004)
# electricCar_one = ElectricCar("Mahindra", "Be9", 2026, "600km")
# Car("Toyota", "Fortuner", 2024)
# ElectricCar("BYD", "X1", 2026, 500)
# car_one.CarModel = "Fortuner"
# car_one.get_brand()
# print(car_one.ManufactureYear,car_one.CarModel,car_one.get_brand())
# print(car_one.fuel_type())
# print(electricCar_one.DriveRange)
