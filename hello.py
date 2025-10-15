# x = "computer science course"
# my_list = x.split(" ")
# print(x.replace("u", "a"))
# print(my_list)


# file = "raw_data.ORC"
# if (file.endswith(".csv")):
#     print("CSV File")


# statement = "How are you? How is your mom? How did you reach here?"  
# print(statement.count("How"))

# demo_str = "Hello"
# demo_var = "10"
# # print (demo_str.isnumeric())
# print(demo_var.isnumeric())

#nested if
# x = 210
# if (x==10):
#     print("The number is ten.")
# elif (x>100):
#    if ((x>100) & (x<200)):
#        print("Between 100 & 200")
#    else:
#        print ("Greater than 200")
  
# else:
#     print("The number is not 10")

#loops-iterations
# tbl_list =["order", "products", "customers"]

# for i in tbl_list:
#     print(i)
#     for x in (i):
#         print(x)

#continue, break
# tbk_list = [ "products", "order", "customers"]
# for i in tbk_list:
#     if(i.lower()=="order"):
#         continue
#     print(i)

# x = 1
# while(x<11):
#     print(x)
#     x = x+1

# while(1==1):
#     print("hello")
#     x=x+1
#     if(x>10):
#         break

#list
# my_list = [1,2, "Riya", ["aa", "cc"], 4, 5,6,7,8]
# # print(my_list[-4:])
# # print(my_list[:])
# my_list.append(3000)
# my_list.insert(1, "Computer")
# my_list.pop()
# print(my_list[::2])
# print(my_list[::3])
# print(my_list)

# my_list = [1,2,3,4,5,6]
# for i in reversed(my_list):
#      print(i)

# my_list.reverse()
# print(my_list)

# my_list[::-1]
# print(my_list)

# my_list = [1,2,3,4,5]
# new_list = []

# for i in my_list:
#     new_list.append(i*i)

# print(new_list)

# list= [55, 44, 45, 32, 12]
# even_list= [ i for i in list if (i %2) ==0 ]
# print(even_list)

# new_list = [i+2 for i in list]
# print (new_list)

#dictionary
# my_dictionary = {"x":1, "y": 2, "z":3, "demo":{"a":1,"c":3}}
# my_dictionary["x"]=10
# my_dictionary.pop("z")

# print(my_dictionary['demo']['a'])

#sets
# a = {1,2,3,4,5}
# b = {10,11,12,14,4,5}

# print(a.union(b))

#tuple
# my_tup = (1,2,3,4,5)
# print(my_tup)
# my_tuplist = list (my_tup)
# my_tuplist.append(6)
# print(my_tuplist)
# my_tup = tuple(my_tuplist)
# print(my_tup)

#functions
def my_func(p_x):
    if (p_x>10):
        print("Greater than 10")
    else:
        print("IDK")
    return p_x
my_func(120)