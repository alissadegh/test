#مهارت ریاضی و متغیر ها 
produst_name = "گوشی"
price = 500
quantity = 3
total_cost = price * quantity
print(total_cost)







print("**********************************************")
print("*  daneshgahe olom fonone brname nevisi  *")


full_name = "*  ali sadeghi  *"
age = 16
student_number = 123456789
field_of_study = "*  alum python  *"


print(f"name: {full_name}")
print(f"age: {age}")
print(f"student_number: {student_number}")
print(f"field_of_study: {field_of_study}")
print("**********************************************")



print(type(full_name))
print(type(age))
print(type(student_number))
print(type(field_of_study ))










print("       \n        ")

name = "ali"
Last = "sadeghi"
full_name1 = "ali sadeghi" 
age = 16
Height = "180 cm"
city = "tehran"



print("""--------------------------------------------
                 USER PROFILE
 --------------------------------------------""")
print(" \n ")
print(f"name :               -{name}-")
print(f"last :               -{Last}-")
print(" \n ")
print(f"full name :          -{full_name1}-")
print(" \n ")
print(f"age :                -{age}-")
print(f"height :             -{Height}-")
print(f"city  :              -{city}-")
print(" \n ")
print(f"First letter :       -{name[0]}-")
print(f"Last letter  :       -{Last[-1]}-")
print(" \n ") 
print(f"Upper  :             -{full_name1.lower()}-")
print(f"title  :             -{full_name1.title()}-")

print(" \n ")
print("--------------------------------------------")
print(" \n ")
print(f"full name lengyh  :  -{len(full_name1)}-")
print(f"Contains 'a' :       -{"d" in Last}-")
print(f"City after replace  :-{city.replace("tehran" , "mashhad")}-")
print(type(name))
print(type(Last))
print(Last[:3])
print(full_name1[-3:])

print(dir(str))
ss = "dd"
ss.__class__
