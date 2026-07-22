import os
print ("Hello Ashish Jaiswal!")
a= input ("enter a number")
print ("your number is:", a)

             

age = int(input('Enter your age = '))

if age >= 18 and age < 101:
 print('You can vote!')

elif age >= 101:
 print('Greater than 101')

elif age <= 0:
 print('Invalid age')

else:
 print('You are not eligible to vote.')

############# condition check methods

str = 'Python'
print(str.startswith('P'))

str = 'Python'
print(str.endswith('P'))

str = 'Python'
print(str.endswith('n'))

str = 'Python'
print(str.isalpha())

str = 'Python1'
print(str.isalpha())

str = 'Python'
print(str.isalnum())

##### similarly  we have isdigit

## membership method
in - True/False
not in - opposite

lst_1 = [1,2,3,4,5]
check = int(input('enter a number to check = '))
if check in lst_1:
   print("Found")
else:
   print("Not Found")


###############3  alias

lst_1 = [1,2,3]
lst_2 = lst_1
print(lst_2)


lst_1 = [1,2,3]
lst_2 = lst_1
lst_2[0] = 100
print(lst_2,lst_1)


lst_1 = [1,2,3]
lst_2 = lst_1.copy()
lst_2[0] = 100
print(lst_2,lst_1)

############ append @ end
a = [1,2,3]
a.append(4)
print(a)

############ extend 
a = [1,2,3]
b = [4,5,6]
a.extend(b)
print(a)

############ insert method, insert at any position with index
a = [1,2,3]
a.insert(0,"Hi Ashish")
print(a)


a = [1,2,3]
a.insert(2,"Hi Ashish")
print(a)

############# Remove method use to remove list data, need to mention value itself
a = [1,2,3,4]
a.remove(4)
print(a)

#########  Pop method to remove value through index number
a = [1,2,3,4]
a.pop(3)
print(a)   # remove index 3value i.e 4

a = [1,2,3,4]
popped = a.pop(3)
print(popped)  # print which value we popped throgh index


############ clear method to clear list
a = [1,2,3]
a.clear()
print(a)

a = [1,2,3,4,5,6]
index = a.index(5)   # print index of number 5 in list
print(index) 

####### count
a = [1,2,3,"Hi",3,7,3,2,1,"Hi"]
counter = a.count(3)  #return number of occurence of value 3 
print(counter)

######## sort default in asc order

a = [1,4,6,9,-10,-7,60,32,2]
sorter = a.sort()
print(sorter)

a = [1,4,6,9,-10,-7,60,32,2]
a.sort()
print(a)

######## reverse
a = [1,2,3,4]
a.reverse()
print(a)

############### min/max
a = [1,2,6,8,90,45,32,89,67]
print(max(a))
print(min(a))

############## fetch the commomn elements from the 2 different list
a = [1,2,4,3,5]
b = [3,6,5,7,8]
s1 = set(a)
s2 = set(b)
s3 = s1.intersection(s2)
print(list(s3))

###### range function 
#start
#stop
#step
### a = list(start,stop,step)
a = list(range(1,21,1))
print(a)

############3 Dictionary ##############

# key -- value  fruit : apple
# order
# mutable
# dynamic
# defined in {}

my_dict = {
  "Name":"Sagar","Age":100, "Marks":50.55,
}
print(my_dict)

my_dict = {
  "marks":[1,2,3,4]
}
print(my_dict)

# key with same name override with the last 

my_dict = {
  'Fruits':['Banana','Apple','Orange'], 'Category':'Fruit'
}
print(my_dict)
my_dict['Price'] = 100  # with the same method we can update the valu of any key
print(my_dict)

my_dict = {
  'Fruits':['Banana','Apple','Orange'], 'Category':'Fruit'
}
print(my_dict)
my_dict['category'] = 100  # with the same method we can update the valu of any key
print(my_dict)


## del valus from Dictionary

my_dict = {
  'Fruits':['Banana','Apple','Orange'], 'Category':'Fruit'
}
print(my_dict)
del my_dict['Category']  
print(my_dict)

########## Dictionary methods
# get method
method = {
            'age':100,'Fruit':'apple',
}
age = method.get('age','Not_Found')
print(age)

method = {
            'Fruit':'apple',
}
age = method.get('age','Not_Found')
print(age)

# key, values method

employee = {
            'name':'Raju','age':40,'salary':10000,'experience':5
}
keys = employee.keys()
print(list(keys))

employee = {
            'name':'Raju','age':40,'salary':10000,'experience':5
}
values = employee.values()
print(list(values))

# Items method

employee = {
            'name':'Raju','age':40,'salary':10000,'experience':5
}
all_item = employee.items()
print(list(all_item))
  

# pop method

employee = {
            'name':'Raju','age':40,'salary':10000,'experience':5
}
popped = employee.pop('name')
print(popped)
print(employee)

######
squares = {x: x*x for x in range(1,6)}
print(squares)

##### nested Dictionary
programming_lang = {
  "python":{"name":"python","use_case":['ai,ml,webdev,ds']}
  ,"java":{"name":"java","use_case":['app dev']}
}
print(programming_lang)
 
#######loops
employee = {
            'name':'Raju','age':40,'salary':10000,'experience':5
}
for keys in employee:
 print(keys)


employee = {
            'name':'Raju','age':40,'salary':10000,'experience':5
}
for k in employee.values():
 print(k)

employee = {
            'name':'Raju','age':40,'salary':10000,'experience':5
}
for k in employee.items():
 print(k)