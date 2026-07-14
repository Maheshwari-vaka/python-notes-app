1###--------------------lambdafunction---------------------------------###
'''l = [(1, 3), (2, 1), (4, 2)]

result = sorted(l, key=lambda x: x[1])

print(result)'''

2###
'''a=10
b=20

maximum =lambda x, y:x if x>y else y

print(maximum(a,b))'''

###3
'''int =["hello", "world"]

result =list(map(lambda x: x.upper(), int))

print(result)'''

###4
'''int =["madam","hello","level"]

result=list(filter(lambda x: x==x[::-1],int))


print(result)'''

###5
'''s =[1,2,3]
n =3

result=list(map(lambda x: x*n,s))

print(result)'''

###6
'''list ={"a":3,"b":1,"c":2}

result=sorted(list.items(),key=lambda x:x[1])

print(resultl)'''

###7
'''from functools import reduce
l =[1,2,3,4]

odd=list(filter(lambda x :x % 2 !=0,l))

values=reduce(lambda x,y:x * y,odd)

print(values)'''

###8
'''s =[10,20,4,45,99]

product=sorted(s,key=lambda x:x)[-2]


print(product)'''


###9
'''m =[1,2,2,3,4,4]

result=list(set(m))

print(result)'''

###10
'''from functools  import reduce 
l =[[1,2],[3,4],[5]]

flat=[j for i in l for j in i]

reslut=reduce(lambda x,y:x + y,flat)

print(reslut)'''

###11
'''l =["hi","hello","world","py"]

filtered=list(filter(lambda x:len(x)>3,l))

result=max(filtered,key=lambda x:len(x))

print(result)'''

###12
l =["apple","bat","car","dog"]

result=sorted(l,key=lambda x:(len(x),x[-1]))

print(result)


