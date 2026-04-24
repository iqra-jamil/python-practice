
# videos 1 to 6
# print("hello world",end="something")
# print(5,"hellow", sep="~")
# print("BYE")
# print(20*34)
# print("A\tB")
# print("hellow \nworld")
# print("\\")
# #data types and variables
# a=10
# print("value of a" ,a)
# b="iqra"
# print("value of b" ,b)
# c=True
# print("value of c" ,c)
# d=complex(8,2)
# print("Type of a",type(a))
# print("Type of b",type(b))
# print("Type of c",type(c))
# print("Type of d",type(d))
# ............................................................................
#nxt 2 videos 7 and 8 (calculator)
# a=12
# b=3
# print("the value of" ,a, "+" ,b,"is:" ,a + b)
# print("the value of" ,a , "-" ,b,"is :",a-b)
# print("the value of", a ,"//",b ,"is:" ,a//b )
# print("the value of", a ,"/",b ,"is:" ,a/b )
# print("the value of", a ,"%",b ,"is:" ,a%b )
# print("the value of", a ,"**",b ,"is:" ,a**b )
# user_input=input("enter something")
# print("you entered" ,user_input)

# ............................................................................


# data tyoes in python
# if we can use variables in pythin without using data types then why we should care about data types in python
x = str("Hello World")  #string
print("value of x is: ",x)
print("type of x (string) is: ",type(x))
y=1j    #complex
print("value of x is: ",y)
print("type of x is: ",type(y))
y1=complex(1j)    #complex
print("value of y1 is: ",y1)
print("type of y1 is: ",type(y1))
z=["apple", "banana", "cherry"]  #list
print("value of x is: ",z)
print("type of x is: ",type(z))
z1=list(("apple", "banana", "cherry"))  #list
print("value of x is: ",z1)
print("type of x is: ",type(z1))
a=("apple", "banana", "cherry") #tuple
print("tuple without data type: ",a) 
print("type of x is: ",type(a))
a1=tuple(("apple", "banana", "cherry")) #tuple
print("tuple with data type: ",a1)
print("type of x is: ",type(a1))
R=range(5)
print("value of R is: ",R) #range use range(5) use dataype in both cases
print("type of R: ",type(R))
d={"name" : "iqra", "age" : 23}
print("value of d without datatype is: ",d) #dict 
print("type of d: ",type(d))
d1=dict(name = "iqra", age = 23)
print("value of d1 without datatype is: ",d1) #dict 
print("type of d1: ",type(d1))
x = {"apple", "banana", "cherry"} #set without datatype
print("value of (set) x is: ",x)
print("type of (set) x is: ",type(x))
x1 = set(("apple", "banana", "cherry")) #set wit datatype
print("value of x1 (set) is: ",x1)
print("type of x1 (set) is: ",type(x1))
x =  frozenset({"apple", "banana", "cherry"}) #frozenset 
print("value of x (frozenset)  is: ",x)
print("type of x (frozenset)  is: ",type(x))
x1 = frozenset(("apple", "banana", "cherry")) #frozenset
print("value of x1 (frozenset) x1 is: ",x1)
print("type of x1 (frozenset) x1 is: ",type(x1))
x = True #bool
print("type of x (bool)without datatype is: ",type(x))
x1=bool(5)#bool
print("type of x (bool) with datatype is: ",type(x1))
x = None  #NoneType
print("type of x  (NoneType) is: ",type(x))
x = b"Hello"	#bytes	
print("value of  x (bytes) is: ",x)
x = bytearray(5)	#bytearray	
print("value of  x (bytearray(5)) is: ",x)
x = memoryview(bytes(5)) #memoryview
print("value of  x (memoryview(bytes(5))) is: ",x)
# a="12"
# b=3
# print("result of a + b" ,a+b) #will throw type error
a="12" 
b="3"
print("result of a + b" ,a+b) #123
print("result of a + b after type conversion", int(a)+int(b)) #15
a=12
b="3"
print("result of a + b" ,str(a)+b)

string="15"
number=4
string_number=int(string)
print("string number",string_number)
print("type of string number" ,type(string_number))
sum=number+string_number
print("sum of string+number",sum)
#strings in python
print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

a ="""Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)
b = "Hello, World!"
print(b[-5:-2])
a = "  Hello, World! "
print("convert string into upper case",a.upper())
print("convert string into lower case",a.lower())
print("remove white spacing from start and end ",a.strip())
print("replace 'H' with 'j'",a.replace("H","j"))
print("split methood",a.split(","))
a="Hello"
b="world"
c=a+b
print("concatenate and spacing",a+' '+b)
#txt="i am "iqra"" #syntax error
txt="i am \"iqra\"" #fix is to use escape charcter \ or single quote inside dbl quote
print(txt)
a = "Hello, World!"
print(a[1])
# for loop syntax in python
#loop through the latters in word banana
# for x in 'bnanana ':
#     print(x)
x="hello world"
print("length of",len(x))
#To check if a certain phrase or character is  present in a string,
txt = "The best things in life are free!"
print("free" in txt)
#To check if a certain phrase or character is Not present in a string,
print("hy" not in txt)
#yeh tbi print statement print kry ga  jab certain word phrase main nai ho ga
if 'expensive' not in txt:
    print("expensive not found")

#multilines string
# a = "Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua."
# print(a) #will throw error

a = """Lorem"" ipsum dolor sit amet,consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a) #will work

a = "Hello, World!"
print(a.split(","))

#escape charcters
txt = 'It\`s alright.'
print(txt) 
txt = 'It\\s alright.'
print(txt)
txt="Hello\nWorld!"
print(txt)
txt="Hello\rWorld!"
print(txt)
txt="Hello\bWorld!"
print(txt)
txt="Hello\fWorld!"
print(txt)
txt = "\110\145\154\154\157"
print("insert character using octal numbr (0 to 7):",txt) 
txt = "\x48\x65\x6c\x6c\x6f"
print("insert character using hex numbr (0 to 9 and A to F):",txt) 
age=36
txt=f"my age is not {age}"
print(txt)
#placeholders and modifiers
price=100
txt=f"price is {price} rupees" #here price is a placeholder
print(txt)
txt =f"product of 20 and 3 is : {20*3}"
print(txt)
price=78
txt=f"the price is {price:.3f} dollars"
print(txt)

#Methods In Strings
txt = "hello, and welcome to my world."
x=txt.capitalize()
print (x)
txt = "Hello, and Welcome to python world."
x=txt.casefold()
print (x)
txt = "Hello,and Welcome to python world."
x=txt.center(50)
print (x)
txt = "Hello,and Welcome to python world."
x=txt.count('w')
print ("count method in python : ",x)
txt = "Hello,and Welcome to python world."
x=txt.encode()
print ("encoded version of string : ",x)
txt = "Hello,and Welcome to python world."
x=txt.endswith('.')
print ("chck end : ",x)
txt = "H\te\tl\tl\to"
x =  txt.expandtabs(4)
#By default, a tab \t gives 8 spaces in Python.
print(x)
txt = "Hello, welcome to my world."
x = txt.find("welcome")
print(x) #return 7
txt = "Hello, welcome to my world."
x = txt.index("welcome")
print(x) #return 7
#incase value not found
txt = "Hello, welcome to my world."
x = txt.find("jelcome")
print(x) #returns -1
# txt = "Hello, welcome to my world."
# x = txt.index("telcome")
# print(x) #throw error
txt = "Hello, welcome to my world12."
x = txt.isalnum()
print(x) 
txt = "Hello12"
x = txt.isalnum() #alphaumeric
print(x)
txt = "Hello"
x = txt.isalpha()
print(x) 
txt = "Company123"
x = txt.isascii()
print(x)
txt = "1234"
x = txt.isdecimal()
print(x)
txt = "hello world!"
x = txt.islower()
print(x) #will return true
txt = "Hello! Are you #1?"
x = txt.isprintable()
print(x)
txt = "   "
x = txt.isspace()
print(x)
txt = "Hello, welcome to my world."
x = txt.title()
print(x)
txt = "1var"
x = txt.isidentifier()
print(x)
txt = "Hello, And Welcome To My World!"
x = txt.istitle()
print(x)
myTuple=("abc","def","ghi")
x="#".join(myTuple)
print(x)
txt = "Hello, And Welcome To My World!"
x = txt.ljust(34)
print(x, "is a left justified  string")
txt = "Hello, And Welcome To My World!"
x = txt.rjust(34)
print(x, "is a right justified  string")
txt = "57"
x=txt.zfill(10)
print(x) #0000000057
txt = "Hello, welcome to my world welcome."
x = txt.rfind("welcome")
print(x) #will return 27 #same for rindex

#Boolean Values
print(10 > 9)
print(10 == 9)
print(10 < 9)

# if-else statement syntax
a = 200
b = 33
if(b>a): #will return false
 print("b is greater than a")
else:
 print("b is not greater than a")


 #Evalute values and variables
print(bool("abc")) #true
print(bool("")) #false
print(bool(["apple", "cherry", "banana"])) #true

sum1=100+800
sum2=900+sum1
sum3=sum2+sum1
print(sum3) #2700
a=5
b=3
#membership operators in \not in
print(a&b)
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)
fruits = ["apple", "banana", "cherry"]
print("banana" not in fruits)
#identity operators is \is not

x = ["apple", "banana"]
y = ["apple", "banana"]
print(x is not y)
x=[6,6]
y=[6,6]
print(x is not y) #true
x=[8,8]
y=x
print(x is y)


