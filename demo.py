def percen_cal(n,m):
    return m / n * 100





n = int(input("enter total marks:"))

m = int(input("enter obtained marks:"))

percentage = percen_cal(n,m)
print("the percentage is:",percentage)

if percen_cal(n,m) >= 90 :
    print("Excellent")
elif percen_cal(n,m) >=75 :
    print("Good","Next time you have to score more")
elif percen_cal(n,m) <=50:
    print("You need to improve more","Better luck next time")
else :
    print("You are lacking",("dont worry you can improve more"))


