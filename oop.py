# # # # class bank:
# # # #     def bankdetails(self,bank_name,account_holder_name,account_number,account_type,account_balance):
# # # #         self.bank_name = "SBI"
# # # #         self.account_holder_name = "vasanth"
# # # #         self.account_number = 6305929496
# # # #         self.account_type = "savings_account"
# # # #         self.account_balance = 0

# # # #         return self.bank_name,self.account_holder_name,self.account_number,self.account_type,self.account_balance
        
        
# # # #     def deposite(self,cerdit_amount):
# # # #         self.account_balance = self.account_balance + cerdit_amount
# # # #         if self.account_balance >0 :
# # # #             print("amount credited successfully")

# # # #         else:
# # # #             print("invalid transaction")
# # # #         return self.account_balance
    
# # # #     def withdraw(self,debit_amount):
# # # #         if self.account_balance > debit_amount:
# # # #             self.account_balance = self.account_balance - debit_amount
# # # #             print("amount debited successfully")

# # # #         else:
# # # #             print("insufficient balance to debit amount,invalid tranaction")

# # # #             return self.account_balance 
        
# # # #     def check_balance(self):
# # # #         return self.account_balance
    
# # # # s1 = bank()
# # # # print(s1.bankdetails("SBI","vasanth",6305929496,"savings",0))
# # # # print(s1.deposite(200000))
# # # # print(s1.withdraw(50000))
# # # # print(s1.check_balance())


# # # from abc import ABC , abstractmethod

# # # class bank_account(ABC):

# # #     def __init__(self,acc_holder_name,acc_number,ifsc_code,branch_name,acc_type,acc_balance,bank_name):
# # #         self.acc_holder_name = acc_holder_name
# # #         self.acc_number = acc_number
# # #         self.ifsc_code = ifsc_code
# # #         self.branch_name = branch_name
# # #         self.acc_type = acc_type
# # #         self.acc_balance = acc_balance
# # #         self.bank_name = bank_name
# # #         self.transactions = []

# # #     def deposite(self,credit_amount):
# # #         self.acc_balance = self.acc_balance +credit_amount
# # #         self.transactions.append(("credit", credit_amount))
# # #         if self.acc_balance > 0 :
            
# # #             print(f"amount credited successfully,your account balance is {self.acc_balance}")

# # #         else:
# # #             print("invalid transaction")

# # #     def withdraw(self,debit_amount):
# # #         self.acc_balance = self.acc_balance - debit_amount
# # #         self.transactions.append(("debit", debit_amount))
# # #         if self.acc_balance >=  debit_amount:
          
# # #           print(f"amount debited successfully,your account balance is {self.acc_balance}")
# # #         else:
# # #          print(f"insufficient balance to debit the requested amount,your account balance is {self.acc_balance}")

# # #     def check_balance(self):
# # #             return self.acc_balance
# # #             print(f"your account balance is {self.acc_balance}")
    
    
    
# # #     @abstractmethod
# # #     def display_account_details(self):
# # #         pass

# # # class account(bank_account):
# # #     def display_account_details(self):
# # #         print(f"acc_holder_name :{self.acc_holder_name}")
# # #         print(f"acc_number :{self.acc_number}")
# # #         print(f"ifsc_code :{self.ifsc_code}")
# # #         print(f"branch_name :{self.branch_name}")
# # #         print(f"acc_type :{self.acc_type}")
# # #         print(f"acc_balance :{self.acc_balance}")
# # #         print(f"bank_name :{self.bank_name}")
       

# # # s1 = account("vasanth",6305929496,"SBIN00336629","vizag","savings",0,"SBI")

# # # s1.display_account_details()

# # # s1.deposite(100000)

# # # s1.display_account_details()

# # # s1.withdraw(50000)

# # # s1.display_account_details()

# # # s1.check_balance()




# # # class person:
# # #     def __init__(self,name,age):
# # #      self.name = name
# # #      self.age = age

# # # class employee(person):
# # #    def __init__(self,name,age,salary):
# # #       super().__init__(name,age)
# # #       self.salary = salary

# # #    def display_employee_details(self):
# # #     print(f"employee name :({self.name})")
# # #     print(f"employee age : ({self.age})")
# # #     print(f"employee salary : ({self.salary})")

# # # s1 = employee("vasanth",21,0)

# # # s1.display_employee_details()

# # # class animal:
# # #     def sound(self):
# # #         pass

# # # class dog(animal):
# # #     def sound(self):
# # #         return "dog sounds like barks"
    
# # # class cat(animal):
# # #     def sound(self):
# # #         return "cat sounds like meows"
    
# # # class cow(animal):
# # #     def sound(self):
# # #         return "cow sounds like  ammaba"
    
# # # d1 = dog()
# # # c1 = cat()
# # # c2 = cow ()

# # # print(d1.sound())

# # # print(c1.sound())

# # # print(c2.sound())
    

# # # class shape:
# # #     def area(self):
# # #         pass

# # # class circle(shape):
# # #     def __init__(self,radius):
# # #         self.radius = radius 
# # #     def area(self):
# # #             return 3.14*self.radius*self.radius
        
# # # class rectangle(shape):
# # #     def __init__(self,lenght,breadth):
# # #         self.lenght = lenght
# # #         self.breadth = breadth
# # #     def  area(self):
# # #             return  self.lenght * self.breadth 
        
# # # class triangle(shape):
# # #     def __init__(self,base,height):
# # #         self.base = base
# # #         self.height = height
# # #     def area(self):
# # #             return 1/2 * self.base * self.height
        
# # # c1 = circle(6)
# # # r1 = rectangle(2,9)
# # # t1 = triangle(2,9)

# # # print(c1.area())
# # # print(r1.area())
# # # print(t1.area())


# # # class employee:
# # #     def __init__(self,name,salary):
# # #         self.name = name
# # #         self.salary = salary

# # #     def calculate_salary(self):
# # #         pass

# # # class full_time_employee(employee):
# # #     def __init__(self,name,salary,bonus):
# # #         super().__init__(name,salary)
# # #         self.bonus = bonus
# # #     def calculate_salary(self):
# # #         return self.salary + self.bonus

# # # class part_time_employee(employee):
# # #     def __init__(self,name,salary,hours_worked,hour_rate):
# # #         super().__init__(name,salary)
# # #         self.hours_worked = hours_worked
# # #         self.hour_rate = hour_rate
# # #     def calculate_salary(self):
# # #         return self.salary+self.hours_worked * self.hour_rate
    
# # # class contract_employee(employee):
# # #     def __init__(self,name,salary,contract_amount):
# # #         super().__init__(name,salary)
# # #         self.contract_amount = contract_amount
# # #     def calculate_salary(self):
# # #         return self.contract_amount  
    
# # # f1 = full_time_employee("sai",50000,10000)
# # # p1 = part_time_employee("ram",30000,40,100)
# # # c1 = contract_employee("shyam",25000,50000)

# # # print(f"{f1.name},full time employee salary:{f1.calculate_salary()}")
# # # print(f"{p1.name},part time employee salary:{p1.calculate_salary()}")
# # # print(f"{c1.name},contract employee salary:{c1.calculate_salary()}")


# # # class student:
# # #     def __init__(self,name,class_name,roll_number):
# # #         self.name = name
# # #         self.class_name = class_name
# # #         self.roll_number = roll_number
# # #         self._marks = 0
# # #     def set_marks(self,marks):
       
# # #         if  0 <= marks  <= 100:
# # #             self.__marks = marks
# # #         else:
# # #             print("Invalid marks. Please enter marks between 0 and 100.")
# # #     def get_marks(self):
# # #         return self.__marks    
# # # s1 = student("vasanth","Btech",29)

# # # s1.set_marks(85)

# # # print(f"student name : {s1.name}")
# # # print(f"student class : {s1.class_name}")
# # # print(f"student roll number : {s1.roll_number}")
# # # print(f"student marks : {s1.get_marks()}")


# # class user:
# #     def __init__(self,name,phone):
# #         self.__name = name
# #         self.__phone = phone

# #     def get_name(self):
# #         return self.__name
# #     def get_phone(self):
# #         return self.__phone
    
# # class customer(user):
# #     def __init__(self,name,phone,wallet_balance):
# #         super().__init__(name,phone)
# #         self.__wallet_balance = wallet_balance
# #     def add_money(self,amount):
# #         if amount > 0:
# #             self.__wallet_balance += amount
# #             print(f"amount added = {amount}")
# #         else :
# #             print(f"the amount has to be added to wallet to place order")

# #     def place_order(self,amount):
# #         if amount <= self.__wallet_balance:
# #             self.__wallet_balance -= amount
# #             print(f"{self.get__name()} brought the order for{amount}")
# #         else:
# #             print("the amount is insufficient to place order,please add the required amount in wallet to placed the order you whished for ")

# #     def check_balance(self):
# #         return self.__wallet_balance 
    
# # class premimum_customer:
# #     def __init__(self,amount):
# #         discount_amount = amount - (amount*0.1)

# #         if discount_amount <= self.__wallet_balance:
# #          print(f"the order placed with 10% discount price")
# #          print(f"{self.get_name} brought the order for {amount}")
# #         else:
# #             print("the amount is insufficient to place order, please add the required amount in wallet to place the order you wished for ")

# # c1 = customer("vasanth", 6305929496,  5000)

# # p1 = premimum_customer("ratnaji rao", 8121802087, 100000)

# # class delivery_patner(user):
# #     def __init__(self,name,number,deliverys_completed,earnings):
# #         super().__init__(name,number)
# #         self.deliverys_completed = deliverys_completed
# #         self.earnings = earnings
# #     def add_payment(self,payments):
# #         self.payments = payments
# #         if payments > 0 :
# #             self.paymwents += payments
# #             print(f"earnings added = {payments}")
# #         if self.payments >= self.earnings :
# #             print(f"{self.payments} = {self.earnings}")
# #         if self.earnings >= self.deliverys_completed :
# #             print(f"the total number of deliverys completed are = {self.earnings}")

# # users = [c1,p1]

# # for u in users:
# #     u.place_order(1000)

        
# class Vehicle:
#     def __init__(self, brand, rental_price_per_day):
#         self.__brand = brand
#         self.__rental_price_per_day = rental_price_per_day

#     def get_brand(self):
#         return self.__brand

#     def get_rental_price_per_day(self):
#         return self.__rental_price_per_day

#     def calculate_rent(self, days):
#         return self.get_rental_price_per_day() * days


# class Car(Vehicle):
#     def __init__(self, brand, rental_price_per_day, seats):
#         super().__init__(brand, rental_price_per_day)
#         self.seats = seats

#     def calculate_rent(self, days):
#         return (self.get_rental_price_per_day() * days) + 500


# class Bike(Vehicle):
#     def __init__(self, brand, rental_price_per_day, helmet_included):
#         super().__init__(brand, rental_price_per_day)
#         self.helmet_included = helmet_included

#     def calculate_rent(self, days):
#         bill = self.get_rental_price_per_day() * days

#         if self.helmet_included:
#             bill += 100

#         return bill


# class LuxuryCar(Car):
#     def calculate_rent(self, days):
#         basic_bill = super().calculate_rent(days)

#         luxury_tax = basic_bill * 0.2

#         return basic_bill + luxury_tax


# class Customer:
#     def __init__(self, name, wallet_balance):
#         self.__name = name
#         self.__wallet_balance = wallet_balance

#     def add_money(self, amount):
#         if amount > 0:
#             self.__wallet_balance += amount

#     def rent_vehicle(self, vehicle, days):
#         total_bill = vehicle.calculate_rent(days)

#         if total_bill <= self.__wallet_balance:
#             self.__wallet_balance -= total_bill

#             print(f"{self.__name} selected {vehicle.get_brand()}")
#             print(f"Bill Amount = {total_bill}")

#         else:
#             print("Insufficient wallet balance")


# c1 = Car("Toyota", 2000, 8)

# b1 = Bike("Yamaha", 500, True)

# l1 = LuxuryCar("BMW", 3000, 4)

# vehicles = [c1, b1, l1]

# for v in vehicles:
#     print(v.calculate_rent(3))


# cust1 = Customer("Vasanth", 50000)

# cust1.rent_vehicle(l1, 2)



import tkinter as tk

def show_name():
    # Clear boot screen
    for widget in root.winfo_children():
        widget.destroy()

    # Name screen (black background like a real phone)
    root.configure(bg="black")

    name_label = tk.Label(
        root,
        text=" hi vasanthkaveri",       # 👈 Change this to your name
        font=("Helvetica",29, "bold"),
        fg="white",
        bg="black"
    )
    name_label.place(relx=0.5, rely=0.5, anchor="center")

    # After 3 seconds, show "unlocked" screen
    root.after(3000, show_home_screen)

def show_home_screen():
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg="#1a1a2e")

    home_label = tk.Label(
        root,
        text="Welcome to iqoo ! ",
        font=("Helvetica", 29, "bold"),
        fg="white",
        bg="#1a1a2e"
    )
    home_label.place(relx=0.5, rely=0.5, anchor="center")

def boot_sequence():
    # Step 1: Show boot logo (like phone turning on)
    root.configure(bg="black")

    boot_label = tk.Label(
        root,
        text="⚡ Booting...",
        font=("Helvetica", 24),
        fg="#888888",
        bg="black"
    )
    boot_label.place(relx=0.5, rely=0.5, anchor="center")

    # After 1.5 seconds, show the name
    root.after(1500, show_name)

# Setup window (phone-like size)
root = tk.Tk()
root.title("Phone Simulation")
root.geometry("360x720")
root.resizable(False, False)
root.configure(bg="black")

# Start boot sequence when window opens
root.after(500, boot_sequence)

root.mainloop()