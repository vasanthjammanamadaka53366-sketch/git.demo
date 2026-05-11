x = int(input("enter  a number :"))
y = int(input("enter a number :"))

arr = list(map(int,input("enter a array:").split()))


arr2 =input("enter a array:")
arr2 =map(input("enter array".split()))

ans = []
for i in arr2 :
    ans.append(int(i))


def say_hello(n) :
    return n+2

l = []

a = ["1 2 3 4 5 6"]
for i in a :
    l.append(say_hello(i))



vals =list(map(say_hello,a))
print(vals)

l2 =list(map(say_hello,arr))

print(l2)
print(arr)
print(ans)






