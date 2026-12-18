#constructor is a special method which will be called whenever the object is created and the parameter are passed while calling a class

class instagram:
    def __init__(self,name,password):  #constructor
        print(f'Hello {name}, Welcome to instagram')

A=instagram("AAAAA","a@123")
B=instagram("BBBBB","b@123")