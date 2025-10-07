numar=input("introduceti un numar intreg") 
nr=int(numar)
x=1
a=1
for i in range(1,nr+1):
    a,x=a*i,nr*x
print(" ")
print(x-a)
