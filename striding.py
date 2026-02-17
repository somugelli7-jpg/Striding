Python 3.15.0a5 (v3.15.0a5:d51cc01c197, Jan 14 2026, 10:47:57) [Clang 17.0.0 (clang-1700.6.3.2)] on darwin
Enter "help" below or click "Help" above for more information.
#Striding
a="cloud computing"
a[::]
'cloud computing'
a[::1]
'cloud computing'
a[::3]
'cucpi'
#striding
#[a:b:c]
#a->starting
#b->ending
#c->Increment
a[::4]
'cdmi'
#positivie striding
a="Data science"
a[::4]
'D e'
a[::2]
'Dt cec'
a[::5]
'Dsc'
a[::8]
'De'
a[1::8]
'an'
a[5:]
'science'
a[3:9]
'a scie'
a[4:10]
' scien'
a[1:8]
'ata sci'
a="python course"
a[0:5:2]
'pto'
>>> a[1:8:3]
'yoc'
>>> a[2:12:3]
'tnos'
>>> a[5:12:4]
'nu'
>>> a[1:11:5]
'y '
>>> a[0:9:2]
'pto o'
>>> #Negative striding"
>>> a="Machine learning"
>>> a[-1:-8:-2]
'gire'
>>> a[-1:-12:-4]
'gr '
>>> a[-2:-16:-5]
'nei'
>>> a[-4:-15:-2]
'naleic'
>>> 'naleic'
'naleic'
>>> a="python course"
>>> a[::-1]
'esruoc nohtyp'
>>> a[7:5:2]
''
>>> a[5:7:2]
'n'
>>> a[1:8:7]
'y'
