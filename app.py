#کود هایی که از دانسته های قبلی به وجود آمده
a = 2+3
b = 2*3
c = 2-3
d = 4/2

print(a)
print(b)
print(c)
print(d)

print("hello")
print("haw are yue")

name = "ali"
last_name = "sadeghi"
age_yue = 14
no = False
my_age = 16
pi = 3.14

print(name)
print(last_name)
print(age_yue)
print(no)
print(my_age)
print(pi)


print("         \n         ")
print("          \n          ")


#از کانال یوتویوب sarvin style coding



#(varibles) وریبل ها | متغیرها

#انواع وریبل ها در لاین بعدی
#int(اعداد صحیح) , flat (اعداد اعشاری) , bool(مقدار درست و غلط) , str(متن است که هر چیزی میتوان در داخلش قرار داد) , complex(فرمول) ,

#True (مقدار صحیح) و Flase (مقدار غلط)
#bool = float (یعنی هر دو اعشاری هستن)
#bool/flote در شرط ها و تصمیم گیری ها کاربرد دارند
#str باید محتوایش در دابلکوت یا سینگلکوت باشد
#complex در فرمول ها کاربرد دارد


number = 10
score = 9.5
finished = True  #True | Flase
full_name = "ali sadeghi"
formolla = 1 + 2j


print(number + 2)
number = number + 1
print(number)

print("          \n           ")
#تابع type

#برای نشان دادن نوع وریبل یا متغیر به کار می رود

print(type(number))
print(type(score))
print(type(finished))
print(type(full_name))
print(type(formolla))

print("         \n        ")

#str

#نحوه قرار دادن دابل کوت و سینگل کوت در بین متن کد 
#"" , '' , \' , \n , \\ , \t , """ """ , ''' '''
#\' , \" برای ایجاد دابلکوت و سینگلکوت در بین خروجی کد
#\n برای نشان دادن یک ادامه متن کد در لاین بعدی
#\\ برای نشان دادن یک بک اسلش در خروجی
#\t برای فاصله گذاری در خروجی کد به کار میره 
#""" """ , ''' ''' برای نوشتن کد در چند لاین 

full_name1 = "ali ' sadeghi"
full_name2 = 'ali " sadeghi'
full_name3 = "ali \' sadeghi"
full_name4 = "ali \" sadeghi"
full_name5 = "ali \t sadeghi"
full_name6 = "ali \n sadeghi"
full_name7 = """ ali

sadeghi 
age = 16 """
full_name8 = '''ali
sadeghi
age = 15.<x
may = 185'''
full_name9 = "ali \\ sadeghi"


print(full_name1)
print(full_name2)
print(full_name3)
print(full_name4)
print(full_name5)
print(full_name6)
print(full_name7)
print(full_name8)
print(full_name9)

print("       \n       ")
#تابع lan
# (len برای شمارش طول کد یا همان تعداد کاراکتر های کد)

print(len(full_name1))
print(len(full_name2))
print(len(full_name3))
print(len(full_name4))
print(len(full_name5))
print(len(full_name6))
print(len(full_name7))
print(len(full_name8))
print(len(full_name9))


print("       \n        ")



#استفاده از براکت []
#برای نشان دادن حروف یا کاراکتر های داخل متغیر به کار میره 
#[start : stop : step] فرمولش
#کاراکتر اول از صفر شروع میشه

print(full_name9[0])   #کاراکتر اول
print(full_name9[1])   #کاراکتر دوم 
print(full_name9[2])   #کاراکتر سوم

#آخرین کاراکتر با منفی یک شروع میشه

print(full_name9[-1])  #کاراکتر اول از آخر
print(full_name9[-2])  #کاراکتر دوم از آخر
print(full_name9[-3])  #کاراکتر سوم از آخر

#جدا کردن بخشی از کاراکتر ها یا محتوای کد 


print(full_name9[0:3]) #جدا کرد کاراکتر های اول تا سوم 
print(full_name9[0:2])  #جدا کردن کاراکتر های یک تا دو
print(full_name9[0:6])  #جدا کردن کاراکتر های یک تا هفت
print(full_name9[5:7])  #جدا کردن کاراکتر های چهار تا شش
print(full_name9[5:-1])  #جدا کردن کاراکتر های چهار تا آخرین کاراکتر
print(full_name9[4:])  #جدا کردن کاراکتر های سه تا آخر
print(full_name9[:6])  # جدا کردن کاراکتر های اول تا پنجم


print(       "\n"       )


#چسباندن محتوای یک یا چند وریبل

name2 = "ali"
last = "sadeghi"

#ترکیب این دو

full_name11 = name2 + last  #در این حالت اسپیس یا فاصله ای بین کاراکتر های این دو متغیر وجود ندارد و به این صورت خروجی میدهد : alisadeghi
print(full_name11)

#ترکیب name2 با last +اسپیس

full_name12 = name2 + " " + last  #در این حالت بین کاراکتر ها یا محتوای این دو متغیر اسپیس وجود دارد 
print(full_name12)  

print(        "\n"        )

#farmating string

#برای ترکیب یک یا چند وریبل استرینگ و فرمول های ریاضی و ترکیب هر چیز به کار میره
#حتی برای ترکیب وریبل عملیاتت ریاضی و چیزز های دیکه به کار میره

name3 = "ali"
last2 = "sadeghi"
full_name13 = f"{name3}{last2}"    #در این حالت محتوای این دو وریبل به هم چسبیده اند
print(full_name13)
full_name14 = f"{name3} {last2}"  #اما در این حالت بینشان یک اسپیس است 
print(full_name14)

#ترکیب وریبل استرینگ و عملیات ریاضی
full_name15 = f"name: {name3} - last name: {last2} - age: {4*4}"
print(full_name15)

#در این حالت عملیات ریاضی انجام نمیشود
full_name16 =  f"name: {name3} - last name: {last2} - age: {4*4} weight: 8*10"
print(full_name16)

print("        \n         ")


# متد
#نکته : در پایتون همه چیز در یک کلاس است
# متد ها عملیات هایی هستن که روی یک وریبل انجام میدهیم
#upper(تبدیل تمام حروف وریبل به حروف کپتال یا بزرگ) , lower(تبدیل تمام حروف وریبل به حروف اسمال یا کوچک) , title(تبدیل حر اول وریبل به حرف بزرگ) , strip ( برای از بین بردن اسپیس های اول  و اخر وریبل )  , find(برای فهمیدن اینکه آیا داخل وریبل مورد نظر متن یا خیز های دیگه است و یا برای فهمیدن محل قرار گرفتن یک حروف به کار میره)
#نکته ای که در باره متد ها استباه کردم : باید به غیر از پرینت خود متد هم پرانتز داشته باشه
full_name17 = "ali sDEghi"
print(full_name17.upper())
print(full_name17.lower())
print(full_name17.title())

full_name18 = "   ali sadeghi     "
print(full_name18)  #در واقع این اشتباه است 
print(full_name18.strip()) #این درست است 
#پس نتیجه میگیریم که strip فاصله های اضافی رو حذف میکنه

#اضافه کنیم l خب حالا اگر بخواهیم فقط فاصله های اول حذف بشه به اول استریپ
#یا همان lstrip
print(full_name18.lstrip())

#حالا اگر بخواهیم فاصله های آ خر حذف شود به اول استریپ r اضافه میکنیم
#یا همان rstrip
print(full_name18.rstrip())


print(full_name17.find("ali"))  #اعداد حسابی یعنی وجود دارد و برای مثال صفر یعنی این متن در محل صفر قرار دارد
print(full_name17.find("D"))  #نکته ای که اینجا به ان برخوردم این بود که باید حروف بزرگ رو به صورت بزرگ وارد متد کنیم و حروف کوچک رو کوچک
print(full_name17.find("i"))
print(full_name17.find("vahab"))  #اعداد منفی یعنی این متن در وریبل مورد نظر وجود ندارد
print(full_name.find("5"))

print("      \n       ")

#متد in , not in 
#برای دقیق فهمیدن وجود داشتن یک محتوا در داخل یک وریبل به صورت زیر عمل میکنیم

father = "vahab"
print("vahab" in father)
print("sadeghi" in father)

#برای سوال های منفی به صورت زیر عمل میکنیم

print("ali" not in father)
print("vahab" not in father)

print("       \n        ")

#replace 
#برای جایگزین کردن متنی به جای متن اصلی وریبل به کار میره 

print(full_name18.replace("ali" , "vahab"))  #در اینجا به جای متن علی وهاب نوشته شد


print("       \n       ")


#وریبل های ریاضی 
#عملیات های ریاضی

a = 1
b = 20

print(a + b)
print(a - b)
print(a * b)
print(a / b)

#عملیات های ریاضی رو هم به صورت بالا و هم به صورت زیر میتوام انجام داد

print(2 + 3)
print(2 - 3)
print(2 * 3)
print(2 / 3)

#متد های ریاضی
#برای مثال وقتی 3 رو تقسیم بر 2 میکنیم میشود 1.5

print(3 / 2)

#حالا برای اینکه فقط واحت کامل رو نشان بده در خروجی به جای یک ممیز دو ممیز قرار میدهیم

print(3 // 2)

# برای به توان رساندن یک عدد به صورت زیر عمل میکنیم
#برای این کار از دو ستاره استفاده میکنیم

print(3 ** 2)

# استفادهround برای روند کردن از تابع   

print(round(20.43))
print(round(20.51))

#استفاده میکنیمabsبرای تبدیل اعداد منفی به اعداد مثبت ار تابع 

print(abs(-22))
print(abs(-22.32))


#استفاده میکنیمimport math برای دسترسی راحت به فرمول های ریاضی از 

import math

print(math.pi)
print(math.sin(90))

# استفاده میکنیم و وریبل استرینگ رو به اینتیجر تبدیل میکنیمint برای جمع دو وریبل استرینگ و اینتیجر از تابع 

first = "1"
secod = 11

print(first + secod)  #در این حالت ارور میده چون یکی از وریبل ها استرینگ و دیگری اینتیجر است

print(int(first) + secod)

print