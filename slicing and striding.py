Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#slicing
a="codegnan"
a[0]+a[1]+a[2]+a[3]+a[4]
'codeg'
a[0:3]
'cod'

a[0:4]
'code'
a="beautiful is better than ugly"
a[0:8]
'beautifu'
a[:9]
'beautiful'
a[:17]
'beautiful is bett'
a[12:18]
' bette'
a[12:19]
' better'
a[25:]
'ugly'
b="simple is better than complex"
a[10:16]
'is bet'
b[10:16]
'better'
b[:5]
'simpl'
b[:6]
'simple'
b[22:]
'complex'
#negative slicing
a=work hard until you succeed
SyntaxError: invalid syntax
a="work hard until you succeed"
a[13:18}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
a[13:18]
'il yo'
c="work hard until you succeed"
c[-18:-13]
' unti'
>>> c[-18:-12]
' until'
>>> c[-23:-18}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
>>> c[-23:-18]
' hard'
>>> c[:-23]
'work'
>>> d="vijayawada is a royal city"
>>> d[:-15]
'vijayawada '
>>> d[-10:-5]
'royal'
>>> d[-4:]
'city'
>>> #striding
>>> a="cloud computing"
>>> a[::]
'cloud computing'
>>> a[::1]
'cloud computing'
>>> b="data science"
>>> a[::4]
'cdmi'
>>> b=[::4}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
>>> b[::4]
'd e'
>>> b[::2]
'dt cec'
>>> b[::5]
'dsc'
>>> b[::8]
'de'
>>> a[1:8]
'loud co'
>>> b[1:8]
'ata sci'
>>> b[:5]
'data '
>>> b[5:]
'science'
b[3:9]
'a scie'
b[4:10]
' scien'
c="python course"
c[0:5:2]
'pto'
c[0:9:2]
'pto o'
c[1:11:5]
'y '
c[5:12:4]
'nu'
c[2:12:3}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
c[2:12:3]
'tnos'
c[1:8:3]
'yoc'
#negative
a="machine learning"
a[-1:-8:-2}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
a[-1:-8:-2]
'gire'
a[-1:-12:-4]
'gr '
a[-2:-16:-5]
'nei'
a[-4:-15:-2]
'naleic'
