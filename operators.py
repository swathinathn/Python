a = 10
b = 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)


#identity operator(is)
x = [1, 2, 3]
y = x
z = [1, 2, 3]
print(x is y)
print(x is z)

#memebership operators
fruits = ["apple","banana","orange"]
print("apple" in fruits)
print("mango" not in fruits)
print("a" in "banana")
print("x" not in "banana")




#----------------------------------------list operators

# list1=["apple",1,2,3,4.5,"banana", True,6,7,8.3,"apple"]
# list2=[12,13,"orange"]
# list5=[] #empty list
# list4=list()
# list6=list((1,2,3)) #convert tuple to list
# print("list6 :",list6)
# print("list1[0] :",list1[0]) #first elemnt 
# print("list1[-1] :",list1[-1])#last element
# print("list1[:4] :",list1[:4]) #first  4 elements
# print("list1[2:] :",list1[2:]) #from index2 to end
# print("list1[2:5] :",list1[2:5]) #from index 2 to 4
# print("list1[:-1] :",list1[::-1])#reverse list
# print("list1+list2:",list1+list2)
# list1[1]="watermelon"
# print("after reassignment",list1)

#------------------------tuple
# tuple1=("apple",1,2,3,4.5,"banana", True,6,7,8.3,"apple")
# tuple2=(12,13,"orange"O)
# tuple5=() #empty tuple
# tuple4=tuple()
# tuple6=tuple((1,2,3)) #convert tuple to list
# print("tuple6 :",tuple6)
# print("tuple1[0] :",tuple1[0]) #first elemnt 
# print("tuple[-1] :",tuple1[-1])#last element
# print("tuple1[:4] :",tuple1[:4]) #first  4 elements
# print("tuple1[2:] :",tuple1[2:]) #from index2 to end
# print("tuple1[2:5] :",tuple1[2:5]) #from index 2 to 4
# print("tuple1[:-1] :",tuple1[::-1])#reverse list
# print("tuple1+tuple2:",tuple1+tuple2)


# tuple1[1]="watermelon"
# print("after reassignment",tule1)#reassingment not posssible

#-----------------dictionary

student= {"name":"ravi", "age":20, "grade":"A"}
print(student["name"])
student["age"]=21 #update
student["course"]= "cs" #add new
print(student)


student2={
    "name":"john",
    "age":20,
    "course":"cs"
}
print(student2["name"])
print(student2.get("age"))
print(student2.keys())
print(student2.values())

#--------------------------------------------Sets--------------------------------------------------------------------

set1={1,2,3,4,5}
set2={"apple","banana","cherry"}
set3=set([1,2,2,3,4])
print("set3:",set3)

#adding and removing
set1.add(6)
print("after add:",set1)
set1.remove(3) #removes elements,error if not present
print("after remove:",set1)
set1.discard(10) #no error if the elemnt is not present
#set operations
a={1,2,3,4}
b={3,4,5}
print("union:",a|b)
print("intersection:",a&b)
print("difference:",a-b)
print("symmetric diff:",a^b)



#if statement

num= int(input("enter a number:"))
if num>5:
    print("greater")
elif num ==5:
        print("equal")
else:
    print("smaller")