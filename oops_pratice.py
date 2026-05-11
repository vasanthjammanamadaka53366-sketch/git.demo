
# class student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print("name",self.name)
#         print("age",self.age)



# b1 = student("vasanth",21)

# b2 = student("harish",21)


# b1.display()
# b2.display()




# class car:
#     def __init__(self,brand,price):
#         self.brand = brand
#         self.price = price
#     def show_details(self):
#         print("brand:",self.brand)
#         print("price:",self.price)

    

# c1 = car("maruthi",300000)
# c2 = car("ertiga",900000)

# c1.show_details()
# c2.show_details()


# 

# class rectangle:
#     def __init__(self,lenght,breadth):
#         self.length = lenght
#         self.breadth = breadth
#     def area(self):
#         return self.length * self.breadth
#     def perimeter(self):
#             return 2*(self.length + self.breadth)
        
# r1 = rectangle(61,29)
# print(r1.area())
# print(r1.perimeter())




# class bank():
#     def __init__(self,bank_name,account_holder_name,account_number,account_type,account_balance):
#         self.bank_name = bank_name
#         self.account_holder_name = account_holder_name
#         self.account_number = account_number
#         self.account_type = account_type
#         self.account_balance = account_balance

#     def deposit(self, credit_amount):
#         if credit_amount >= 0:
#             self.account_balance = self.account_balance + credit_amount
#             print("amount credited successfully")
#         else:
#             print("invalid transaction")
#             return self.account_balance
        
#     def withdraw(self, debit_amount):
#         if debit_amount <= self.account_balance:
#             self.account_balance = self.account_balance - debit_amount
#             print("amount debited successfully")
#         else:
#             print("insufficient balance to debit amount,invaild trancation")
#             return self.account_balance
        
#     def check_balance(self):
#         return self.account_balance
    
# b1 = bank("SBI","vasanth",6305929496,"savings",0)

# b1.deposit(200000)
# b1.check_balance()
# b1.withdraw(50000)
# b1.check_balance()



# class bank:
#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance

#     def display(self):
#         print("name:",self.name)
#         print("balance:",self.balance)

# class savings_account(bank):
#     def __init__(self,name,balance):
#         super().__init__(name,balance)
    
#     def add_interst(self,interst_amount):
#         self.balance = self.balance + interst_amount
#         print("inerst added successfully")
#         return self.balance
    
# s1 = savings_account("vasanth",200000)
# s1.display()
# s1.add_interst(5000)
# s1.display()





# class car:
    
        

#     def start(self):
#         print("car starts with key")
    
# class bike:
    

#     def start(self):
#         print("bike starts with kick")

# c1 = car()
# b1 = bike()

# for vechile in (c1,b1):
#     vechile.start()


from abc import ABC,abstractmethod


class shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class rectangle(shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def calculate_area(self):
        return self.length*self.breadth
    
class circle(shape):
        def __init__(self,radius):
            self.radius = radius
        def calculate_area(self):
            return 3.14*self.radius**2
        
a1 = rectangle(61,29)
c1 = circle(5)

print(a1.calculate_area())
print(c1.calculate_area())