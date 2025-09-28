print ("=====wujud_air=====")
T = int (input ("temperatur suhu = "))
if T <= 0:
    print ("beku")
elif 0 < T <= 100:
    print ("cair")
else:
    print ("uap")

print ("=====Hitungan=====")
a, b, c = 5, 10, 15
if a <= b:
    print (a)
elif a < b <= c:
    print (b)
else:
    print (c)

"===prosedur tukar (a,b)==="
#nilai awal
a = 5
b = 10
print ("sebelum ditukar: a=", a, "b =", b)
#nilai tukar
u = a
a = b
b = u
print ("sesudah ditukar: a=", a, "b =", b)


