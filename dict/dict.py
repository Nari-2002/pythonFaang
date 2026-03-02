#dictionary
#{}
# t=(1,)
# print(type(t))
# s={1}
# d={'a':1,'b':2,'c':3}
# print(type(s))
# print(type(d))
# d={'a':1,'b':2,'c':3}
# del d['b']
# print(d)

# d={'a':1,'b':2,'c':3}
# print(d.items())

# a=[(1,3),(2,4)]
# print(dict(a))


# a=[1,2,3]
# b=[10,11,12]
# d={}
# for i in range(3):
#     d[a[i]]=b[i]
# print(d)

#{1:10,2:11,3:12}
data={}
while 1:
    print("1. enter data  2. show data   3. exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        name=input("Enter student name:")
        age=int(input("Enter student age:"))
        data.update({name:{"name":name, "age":age}})
    if choice==2:
        for i in data.keys():
            print(data[i]["name"],data[i]["age"])
    if choice==3:
        break

# s="narendra"
# f={}
# for i in s:
#     if i in f:
#         f[i]+=1
#     else:
#         f[i]=1
# print(max(f.values()))
