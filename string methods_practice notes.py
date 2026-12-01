Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#find()
a="heyyy hii bro"
a.find("h")
0
a.find("bro")
10
a.find("y")
2
#count()
a.count("hii")
1
a.count("y")
3
a.count("a")
0
a.count("k")
0
#find()
a.find("h")
0
a.find("y")
2
a.find("i")
7
a.find("bro")
10
a.find("a")
-1
a.find("c")
-1
#len()
len(a)
13
a.len()
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a.len()
AttributeError: 'str' object has no attribute 'len'
a.upper()
'HEYYY HII BRO'
a.title()
'Heyyy Hii Bro'
a.capitalize()
'Heyyy hii bro'
a="           huch         "
#strip
a.strip()
'huch'
a.lstrip()
'huch         '
a.rstrip()
'           huch'
#replace
a="heeyyy broo"
a.replace("heeyyy","hiii")
'hiii broo'
b=a.replace("heeyyy","hiii")
b
'hiii broo'
b.capitalize()
'Hiii broo'
b.title()
'Hiii Broo'
b.upper()
'HIII BROO'
b.lower()
'hiii broo'
#split
a="apple banana mango"
a.split()
['apple', 'banana', 'mango']
#join()
a="-"
b="30 11 2026"
a.join(b)
'3-0- -1-1- -2-0-2-6'
b="30","11","2026"
a.join(b)
'30-11-2026'
a="heeeyyyy broo how are you 123"
a.startwith("heeeyyyy")
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    a.startwith("heeeyyyy")
AttributeError: 'str' object has no attribute 'startwith'. Did you mean: 'startswith'?
print(a.startswith("heeeyyyy"))
True
print(a.endswith("123"))
True
a.is alnum
SyntaxError: invalid syntax
a.isalnum
<built-in method isalnum of str object at 0x000001CC89B92060>
print(a.isalpha())
False
a.isdigit()
False
a.isalpha()
False
a.isalnum()
False
print(a.isalnum())
False
type of a
SyntaxError: invalid syntax
type (a)
<class 'str'>
a="hii123"
a.isalnum()
True
a="hii 123"
a.isalnum()
False
>>> a="hiii bro123"
>>> a.isalnum()
False
>>> #escape sequence
>>> a="name\nid\nemail\tadd"
>>> print(a)
name
id
email	add
>>> a.capitalize()
'Name\nid\nemail\tadd'
>>> print(a.capitalize())
Name
id
email	add
>>> print(a.title())
Name
Id
Email	Add
>>> print(a.upper())
NAME
ID
EMAIL	ADD
>>> len(a)
17
>>> a.count()
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    a.count()
TypeError: count expected at least 1 argument, got 0
>>> a.count("i")
2
>>> a.count("l")
1
>>> a.find("i")
5
>>> a.find("a")
1
>>> a.find("l")
12
