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






print("    \n      ")





name2 = "ali"
last2 = "sadeghi"

full_name2 = "ali sadeghi"

age2 = 16
height2 = "180cm"
city2 = "tehran"


print("""-------------------------------------------------
                   USER PROFILE
-------------------------------------------------""")
print(" \n ")
print(f"name :                         *{name2}*")
print(f"last :                         *{last2}*")
print(" \n ")
print(f"full name :                    *{full_name2}*")
print(" \n ")
print(f"age :                          *{age}*")
print(f"height :                       *{height2}*")
print(f"city :                         *{city2}*")
print(" \n ")
print(f"first letter :                 *{name2[2]}*")
print(f"last letter :                  *{last2[0]}*")
print(" \n ")
print(f"upper :                        *{full_name2.upper()}*")
print(f"title :                        *{full_name2.title()}*")
print(" \n ")
print("-------------------------------------------------")

print(" \n ")
print(" \n ")


father_name = "vahab"
mather_name = "fahime"
name3 = "ali"
last_name = "sadeghi"

khanevade_name = "sadeghi"
sarparaste_khanevade = "vahab sadeghi"

phone_sarparast = 989149247713
phone_mather = 989333527534
phone_boy = 989964890035

full_name_father = "vahab sadeghi"
full_name_mather = "fahime gheleg khani"
full_name3 = "ali sadeghi"

adres = "miyane , tark , chror"

azaye_khanewae = "vahab , fahime , ali"




print("""***********************************************************************************************
                                 mshakhasate khanevade
*********************************************************************************************** """)
print(" \n ")

print(f"khanevade :                                                *{khanevade_name}*")

print(" \n ")

print(f"sarparaste khanevade :                                     *{sarparaste_khanevade}*")
print(f"phone_sarparast :                                          *{phone_sarparast}*")

print(" \n ")

print(f"father :                                                   *{father_name}*")
print(f"mather :                                                   *{mather_name}*")
print(f"boy :                                                      *{name3}*")
 
print(" \n ")

print(f"phon fader :                                               *{phone_sarparast}")
print(f"phon mather :                                              *{phone_mather}")
print(f"phon boy :                                                 *{phone_boy}")

print(" \n ")

print(f"full name father :                                         *{full_name_father}")
print(f"full name mather :                                         *{full_name_mather}")
print(f"full name3 :                                               *{full_name3}")

print(" \n ")

print(f"adres :                                                    *{adres}")

print(f"azaye khanewae :                                           *{azaye_khanewae}")

print(" \n ")

print("***********************************************************************************************")


print(" \n ")
print(" \n ")


print(type(full_name))
print(type(mather_name))
print(type(name3))
print(type(last_name))

print(" \n ")

print(type(phone_sarparast))
print(type(phone_mather))
print(type(phone_boy))












print(" \n ")
print(" \n ")
print(" \n ")


print(name3.lower())
print(father_name.lower())
print(mather_name.lower())


print(" \n ")


print(name3.upper())
print(father_name.upper())
print(mather_name.upper())

print(" \n ")


print(name3.islower())
print(father_name.islower())
print(mather_name.islower())

print(" \n ")

print(name3.isupper())
print(mather_name.isupper())
print(father_name.isupper())


print(" \n ")

#پروژه مکتب خونه


x = "Hi this a string"

x = x.lower()
print(x)

print(x.split(" "))

print(" \n ")

#پروژه دست کاری لیست مکتب خونه 

my_list = [1,2,3,4,5]

my_list.remove(3)
my_list.append(10)
print(my_list)

print(" \n ")

#تمرین دیکشنری حاوی میوه مکتب خونه 

fruit_prices = {
    "apple" : "1500" , 
    "banana" : "1000" ,
    "orenge" : "1200"
    }

fruit_prices["banana"] = 1100
fruit_prices.pop("apple")
fruit_prices["apple"] = 1500
print(fruit_prices)






print("MAN AMROZ KIBORD 09KHARIDAM")



print(" \n ")



asami2 = set(["amirmohamad" , "mohamadreza" , "mohamadtaha" , "amirreza"])
asami1 = set(["ali" , "amirreza"])
print (asami1.union(asami2))
print(asami1.intersection(asami2))



print(" \n ")


my_set = {1,1,2,3,5,5,4,8,8,9}
print(my_set)

print(type(my_set))


#مکتب خونه
setA = {1,2,3,4}
setB = {3,4,5,6}

u = setA.union(setB)
i = setA.intersection(setB)

print(u)
print(i)
 

print("ali sadeghi")
ali = {"ghad" : 185 , "vazn" : 85 , "shomare" : 98964890035}



