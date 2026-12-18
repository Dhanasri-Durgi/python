#method overriding-
'''class Hotstar:
    def __init__(self):
        print("Welcome to the Hotstar".center(50,'-'))

    def login(self):
        print("you can login into Hotsatr")
    
    def search(self):
        print("you can search")

    def history(self):
        print("you can see history")
    
    def setting(self):
        print("you can do setting")
    
    def ads(self):
        print("ads will run")

    def quality(self):
        print("quality will be low")

    def videos(self):
        print("you have only limited access")
    
class premium_Hotstar(Hotstar):
    def ads(self):
        print("ads wont run")

    def quality(self):
        print("quality will be high")

    def videos(self):
        print("you have access to every thing")

user1 = Hotstar()
user1.login()
user1.search()
user1.history()
user1.setting()
user1.ads()
user1.quality()
user1.videos()

user2 = premium_Hotstar()
user2.login()
user2.search()
user2.history()
user2.setting()
user2.ads()
user2.quality()
user2.videos()'''

#operator overloading
class Number:
    def __init__(self,n):
        self.n = n
    
    def __add__(self,other):
        return self.n + other.n 
    def __sub__(self,other):
        return self.n - other.n 
    def __mul__(self,other):
        return self.n * other.n 
    def __truediv__(self,other):
        return self.n / other.n 
    def __lt__(self,other):
        return self.n < other.n 
    def __gt__(self,other):
        return self.n > other.n 
    def __eq__(self,other):
        return self.n == other.n 
    def __ne__(self,other):
        return self.n != other.n 
    def str(self):
        return str(self.n)

n1 = Number(10)
n2 = Number(20)

print(n1+n2)
print(n1-n2)
print(n1*n2)
print(n1/n2)
print(n1<n2)
print(n1>n2)
print(n1==n2)
print(n1!=n2)
print(n1,n2)
