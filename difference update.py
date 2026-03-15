Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a={2,3,4,5,6,7,8,9}
>>> b={1,2,3,4,5,6,7,8,9}
>>> a.difference_update(b)
>>> a
set()
>>> b.difference_update(a)
>>> b
{1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> a={3,4,5,6,10,11,12}
>>> b={1,2,3,4,5,6,7,8,9}
>>> a.difference_update(b)
>>> a
{10, 11, 12}
>>> b.difference_update(a)
>>> b
{1, 2, 3, 4, 5, 6, 7, 8, 9}
