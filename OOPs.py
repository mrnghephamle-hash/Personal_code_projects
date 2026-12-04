import datetime as dt

class BankAccount:
    
    def __init__(self, id, balance, name):
        self.__account_id = id
        self.__balance = balance
        self.__account_name = name
        
    def withdraw(self, amount):
        if amount > self.__balance:
            return False
        self.__balance -= amount
        return True
    
    def deposit(self, amount):
        self.__balance += amount
        return True
    
    def check_balance(self):
        return self.__balance
    
    def get_id(self):
        return self.__account_id
    
    
class MilesAccount(BankAccount):
    
    def __init__(self, points, id, balance, name):
        super().__init__(id, balance, name)
        self.__rewards = {"R1" : [5, "Free air"], 
                          "R2" : [7, "1 time coupon for a glass of water"], 
                          "R3" : [10, "Your brain works slightly faster for 1 day"], 
                          "R4" : [15, "2 glasses of water"]}
        self.__points = points
        
    def show_rewards(self):
        print("---Rewards you can claim---")
        for reward in self.__rewards:
            print(f"-{reward}: {self.__rewards[reward][1]} for {self.__rewards[reward][0]} points")
        print("---------------------------")  
                  
    def claim(self, reward):
        if reward in self.__rewards:
            if self.__points >= self.__rewards[reward][0]:
                self.__points -= self.__rewards[reward][0]
                return f"You claimed {self.__rewards[reward][1]}, you have {self.__points} points left"
            else:
                return "You don't have enough points"
        return "Reward doesn't exist"
    
    def add_points(self, add_points):
        self.__points += add_points
        print(f"Added {add_points} points. Total points is {self.__points}")
        return True
    
    
class SavingsAccount(BankAccount):
    
    def __init__(self, interest, id, balance, name):
        super().__init__(id, balance, name)
        
        self.__interest = interest
        
    def add_interest(self, number_of_times):
        interest_amount = super().check_balance()*((self.__interest+1)**number_of_times)-super().check_balance()
        super().deposit(interest_amount)


class BankEvent:
    
    def __init__(self, title, date):
        self.__attenders = []
        self.__title = title
        self.__date = dt.datetime.strptime(date, "%d/%m/%y")
        
    def add_person(self, person):
        self.__attenders.append(person)
        
    def party(self):
        print("Hooray", self.__title, "on", self.__date)
        print("With us we have:")
        for person in self.__attenders:
            print(person[1])
            
    def days_until(self):
        now = dt.datetime.now()
        return (self.__date - now).days + 1
    
    def get_date(self):
        return self.__date


class Customer:
    
    def __init__(self, id, name):
        self.__id = id
        self.__name = name
        self.__accounts = []
        self.__subbed_events = []
        
    def add_account_typed(self, account_type):
        if account_type == "Savings":
            info = input("Enter the interest, account ID, starting balance, account name: ").split()
            self.__accounts.append(SavingsAccount(float(info[0]), info[1], float(info[2]), info[3]))
        elif account_type == "Miles":
            info = input("Enter the starting points, account ID, starting balance, account name: ").split()
            self.__accounts.append(MilesAccount(int(info[0]), info[1], float(info[2]), info[3]))
        elif account_type == "Normal":
            info = input("Enter the account ID, starting balance, account name: ").split()
            self.__accounts.append(BankAccount(info[0], float(info[1]), info[2]))
        else:
            print("Invalid account")
            
    def add_account_progr(self, account_obj):
        self.__accounts.append(account_obj)
            
    def subscribe(self, event_obj):
        for event in self.__subbed_events:
            if event.get_date() == event_obj.get_date():
                print("Same date as other event")
                return False
        for account in self.__accounts:
            if isinstance(account, SavingsAccount):
                if account.check_balance() > 1000:
                    if event_obj.days_until() > 0:
                        event_obj.add_person((self.__id, self.__name))
                        self.__subbed_events.append(event_obj)
                        return True
                    else:
                        print("Event has passed")
                        return False
                else:
                    print("Too poor")
                    return False
            else:
                print("No savings account")
                return False
            
            
    
    def get_account(self, id):
        for account in self.__accounts:
            if id == account.get_id():
                return account
        print("Account not found")
        return None
        
   
party1 = BankEvent("Party", "6/2/26")
print(party1.get_date())
print(party1.days_until(), "day(s) until the party")

    
bob = Customer(12121212, "bob")

acc1 = SavingsAccount(0.07, 12, 10000, "a")
bob.add_account_progr(acc1)

print(bob.subscribe(party1))

# bob.add_account_progr(acc1)

# bob_miles = bob.get_account(12)
# bob_miles.show_rewards()
# print(bob_miles.claim("R1"))
# bob_miles.add_points(1)
# bob_miles.withdraw(20)
# print(f"Current balance is: {bob_miles.check_balance()}")