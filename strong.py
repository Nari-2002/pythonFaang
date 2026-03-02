n=int(input())
t=n
s=0
while n>0:
    d=n%10
    p=1
    i=1
    while i<=d:
        p=p*i
        i=i+1
    s=s+p
    n=n//10
if(s==t):
    print("yes")
else:
    print("no")