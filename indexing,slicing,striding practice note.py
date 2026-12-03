Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
#positive indexing
a="hello world"
a[0]+a[1]+a[2]+a[3]+a[4]
'hello'
a[5]
' '
a[6]+a[7]+a[8]+a[9]+a[10]
'world'
a="educational tour visit"
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]+a{7]+a[8]+a[9]+a[10]
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]+a[7]+a[8]+a[9]+a[10]
'educational'
a[11]
' '
a[12]+a[13]+a[14]+a[15]
'tour'
a[16]
' '
a[17]+a[18]+a[19]+a[20]+a[21]
'visit'
#negative indexing
a="hello world"
a[-1]+a[-2]+a[-3]+a[-4]+a[-5]
'dlrow'
a[-5]+a[-4]+a[-3]+-2]+a[-1]
SyntaxError: unmatched ']'
>>> a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'world'
>>> a[-6]+a[-7]+a[-8]
' ol'
>>> a[-11]+a[-10]+a[-9]+a[-8]+a[-7]
'hello'
>>> #slicing
>>> a="hello world"
>>> a[0:5]
'hello'
>>> a[:5]
'hello'
>>> a[1:5]
'ello'
>>> a[2:6]
'llo '
>>> a[0:10]
'hello worl'
>>> a[:11]
'hello world'
>>> a[2:10]
'llo worl'
>>> #striding
>>> a="hello world"
>>> a[:5:1]
'hello'
>>> a[2:10:1]
'llo worl'
>>> a[-11:-1:1]
'hello worl'
>>> a[-11:0:1]
''
>>> a[-11::]
'hello world'
>>> a[:::]
SyntaxError: invalid syntax
>>> a[::-1]
'dlrow olleh'
>>> a[::1]
'hello world'
