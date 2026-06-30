Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods

len()
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    len()
TypeError: len() takes exactly one argument (0 given)
#len()
a="python"
len(a)
6
b=""
len(b)
0
a="python course"
len(a)
13
a="  "
len(a)
2


#count()
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
count("star")
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    count("star")
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("star")
1
a.count("i")
3


#find  a string
a="code"
a[1]
'o'
a.find("d")
2
a.finf(e")
       
SyntaxError: unterminated string literal (detected at line 1)
a.find("e")
       
3
b="hello"
       
a[2]
       
'd'




#escape sequences
       
#\n->new line
       
##\t->tab space
       
a="name\nmobile\tmailid\nclg"
       
print(a)
       
name
mobile	mailid
clg
b="name:chandrusha\nmobile:1234567890\tmailid:chandupeiya@gmail.com\nclg:mlwe"
       
print(b)
       
name:chandrusha
mobile:1234567890	mailid:chandupeiya@gmail.com
clg:mlwe


#replace()
       
a="wait untill you succeed"
       
a.replace("wait","work")
       
'work untill you succeed'
a
       
'wait untill you succeed'
b="wait wait untill you succeed"
       
b.replace("wait","work")
       
'work work untill you succeed'
b
       
'wait wait untill you succeed'
a
       
'wait untill you succeed'


#lower()
       
b="HI"
       
b.lower()
       
'hi'
b."HI"
       
SyntaxError: invalid syntax
b="HI"
       
b.lower()
       
'hi'
c="python"
       
c.upper(0)
       
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    c.upper(0)
TypeError: str.upper() takes no arguments (1 given)
c[0].upper()
       
'P'
c.capitalize()
       
'Python'
a="python coursse"
       
a.tittle()
       
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    a.tittle()
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
a.title()
       
'Python Coursse'


#some cases
       
a="java"
       
a.isupper()
       
False
a.islower()
       
True
a.isdigit()
       
False
a.isalpha()
       
True
d=1234
       
d.isdigit()
       
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    d.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
d="1234"
       
d.isdigit()
       
True
d.isalnum()
       
True
e="chandu@499"
       
e.isalnum()
       
False
f="chandu1234"
       
f.isalnum()
       
True


a="hello python"
       
a.startswith("h")
       
True
a.endswith(n")
           
SyntaxError: unterminated string literal (detected at line 1)
a.endswith("n")
           
True


#strip()
           
#lsstrip(),rstrip()
           
a="                 chandu                       "
           
a.strip()
           
'chandu'
a.lsstrip()
           
Traceback (most recent call last):
  File "<pyshell#97>", line 1, in <module>
    a.lsstrip()
AttributeError: 'str' object has no attribute 'lsstrip'. Did you mean: 'lstrip'?
a.lstrip()
           
'chandu                       '
a.rstrip()
           
'                 chandu'



#split()
           
a="python  django  course"
           
a.split()
           
['python', 'django', 'course']
b="i am in vija"
           
b.split()
           
['i', 'am', 'in', 'vija']
c="codegnan"
           
c.split()
           
['codegnan']


#join()
           
a="addanki   ongole    guntur"
           
"".join(a)
           
'addanki   ongole    guntur'
" ".join(a)
           
'a d d a n k i       o n g o l e         g u n t u r'
b="addanki","ongole","guntur"
           
"".join()
           
Traceback (most recent call last):
  File "<pyshell#117>", line 1, in <module>
    "".join()
TypeError: str.join() takes exactly one argument (0 given)
"".join(b)
           
'addankiongoleguntur'
" ".join(b)
           
'addanki ongole guntur'
"l".join(b)
           
'addankilongolelguntur'


#concatenation
           
a="hello"
           
b="world"
           
print(a+b)
           
helloworld
fname="chandu"
           
lname="adsu"
           
print(fname+lname)
           
chanduadsu
print(fname+""+lname)
           
chanduadsu
print(fanme+" "+lname)
           
Traceback (most recent call last):
  File "<pyshell#131>", line 1, in <module>
    print(fanme+" "+lname)
NameError: name 'fanme' is not defined. Did you mean: 'fname'?
print(fname+" "+lname)
           
chandu adsu
print(fname.title()+""+lname.tittle())
           
Traceback (most recent call last):
  File "<pyshell#133>", line 1, in <module>
    print(fname.title()+""+lname.tittle())
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
print(fname.title()+" "+lname.tittle())
           
Traceback (most recent call last):
  File "<pyshell#134>", line 1, in <module>
    print(fname.title()+" "+lname.tittle())
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
print(fname.title()+""+lname.title())
           
ChanduAdsu
\
print(fname.title()+" "+lname.title())
           
Chandu Adsu


#formating
           
a=4
           
b=8
           
print(a+b)
           
12
print("the sum is",a+b)
           
the sum is 12
x="chandu"
           
print("name is",x)
           
name is chandu

#format method
           
a="motu"
           
b="patlu"
           
print("hello",a+b)
           
hello motupatlu
print("hello  {}{}".format(a,b))
           
hello  motupatlu
>>> print("hello  {} {}".format(a,b))
...            
hello  motu patlu
>>> print("hello {} hello {}.format(a,b))
...       
SyntaxError: unterminated string literal (detected at line 1)
>>> print("hello  {} hello{}".format(a,b))
...       
hello  motu hellopatlu
>>> print("hello  {} hello {}".format(a,b))
...       
hello  motu hello patlu
>>> 
>>> 
>>> #fstring
...       
>>> a="sita"
...       
>>> b="ram"
...       
>>> print(f"hello {a}{b}")
...       
hello sitaram
>>> print(f"hello {a}  {b}")
...       
hello sita  ram
>>> print(f"hello {a}  hello {b}")
...       
hello sita  hello ram
>>> 
>>> 
>>> 
>>> #task
...       
>>> a=4
...       
>>> b=5
...       
>>> c=a*b
...       
