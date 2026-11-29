Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
arthmetic
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    arthmetic
NameError: name 'arthmetic' is not defined
#arthmetic
a=2
b=5
print(a+b)
7
print(b-a)
3
print(a*b)
10
print(a//b)
0
a/b
0.4
a**b
32
a%b
2
#assignment
a=2
b=4
a+=b
a
6
a-=b
a
2
a*=b
a
8
a/=b
a
2.0
a//+b
0.0
a=2
b=4
a//=b
a
0
a=2
b=4
a**=b
a
16
a%=b
a
0
#comparisiona=3

a=10
b=16
a<b
True
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
#logical
a=10
b=15
a<b and a!=b
True
a
10
a>b or a=b
SyntaxError: cannot assign to expression
a
10
,
a<b or a=b
SyntaxError: cannot assign to expression
a<b or a>b
True
a>b or a<b
True
a!=b or a==b
True
a!=b and a>=b
False
a<b or a>=b
True
a<b and a>=b
False
not true
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
not True
False
not False
True
7
7
#identify
a=10
a is int
False
type(a) is int
True
type(a) is not int
False
type (a) is float
False
type (a) is not float
True
type(a) is str
False
type (a) is not str
True
type (a) is complex
False
type (a) is not complex
True
type (a) is bool
False
type (a) is not bool
True
>>> 
>>> #membership
>>> a=2,3,4,5,6,7,8,9
>>> 10 in a
False
>>> 2 in a
True
>>> 10 is not in a
SyntaxError: invalid syntax
>>> 10 not in a
True
>>> 10,11 not in a
(10, True)
>>> 
>>> #bitwise
>>> a=4
>>> b=6
>>> bin(a)
'0b100'
>>> bin(b)
'0b110'
>>> a&b
4
>>> a^b
2
>>> a|b
6
>>> a$b
SyntaxError: invalid syntax
>>> a<<b
256
>>> a>>b
0
>>> a~b
SyntaxError: invalid syntax
>>> ~a
-5
>>> ~b
-7
