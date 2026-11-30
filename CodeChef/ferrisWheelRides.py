# cook your dish here
x,p,m = map(int,input().split())
if x >= 5:
    cost =(x-1)*p 
else:
    cost = x*p 
if m >= cost:
    print("YES")
else:
    print("NO")
