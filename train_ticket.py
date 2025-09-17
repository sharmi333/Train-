from datetime import datetime
import random
print("welcome to booking system")
class trainticket:
    def __init__(self):
        self.n=[]
        self.name=input("Enter your name:")
        self.gender=input("Enter your gender:")
        self.age=int(input("Enter your age:"))
        self.source=input("Enter your source :")
        self.destination=input("Enter your destination:")
    def calculate_price(self):
        prices = {"ac":1500,"sleeper":800,"second_sitting":400}
        self.p=(input("Enter your coach:"))
        if self.p=="ac":
            print("The ac prices is 1500")
        elif self.p=="sleeper":
            print("The sleeper prices is 800")
        elif self.p=="second_sitting":
                print("The second sitting prices is 400")
        else:
            print("invalid option")
    def berth(self):
        berth={"upper":1,"middle":2,"lower":3}
        self.b=input("Enter your berth seat type:")
        if self.b=="lower":
            print("your lower seat is booked")
        elif self.b=="upper":
            print("Your upper seat is booked")
        elif self.b=="middle":
            print("Your middle seat is booked")
        else:
            print("invalid option")
    def mobile(self):
        while True:
            mobile=input("Enter your mobile number:")
            if len(mobile)==10:
                print("login")
                break
            else:
                print("invalid")
    def aadhar(self):
        while True:
            aadhar=input("Enter your aadhar number:")
            if len(aadhar)==12:
                print("login successful")
                break
            else:
                print("Try again please")
    def bill(self):
        self.amount=599
        self.no_of_ticket=int(input("enter your ticket:"))
        self.tax=5
        print(f"tax:{self.tax}")
        b=self.amount*self.no_of_ticket
        tax=b*(self.tax/100)
        total=b+tax
        print(total)
            
obj1=trainticket()
obj1.calculate_price()
obj1.berth()
obj1.mobile()
obj1.aadhar()
obj1.bill()
                
                
   
         
    
