
def current_bill(units):
    if units <=100:
        bill = units * 2
    elif units <=200:
        bill = ((100*2)+(units-100)*5)
    else:
        bill = ((100*2)+(100*5)+(units-100)*5)
        return bill
    

units = int(input("enter obtained units:"))

bill = current_bill(units)

print("the total current bill is:",bill)







        