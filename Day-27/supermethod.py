#we are using super() when ever we are having same method names for the parent and child class
#when we need to call the method from the parent class we need to use super() in the child class but this super() will point towards the method in the parent class
#it is applicable only for multilevel and hierarichal inheritance


'''class whatsappv1:
    def status(self):
        print("you can upload an image or video as status for 24 hours")

class whatsappv2(whatsappv1):
    def status(self):
        super().status()  #it will point towards the method in the parent class
        print("you can react/reply to the status")

class whatsappv3(whatsappv2):
    def status(self):
        super().status()
        print("you can like the status and add the song")

print('-------------user-1--------------')
user1=whatsappv1()
user1.status()

print('-------------user-2--------------')
user2=whatsappv2()
user2.status()   #here if we don't use super() it will give output of the status() from the whatsappv2 class

print('-------------user-3--------------')
user3=whatsappv3()
user3.status()'''


#classmethod() is used for the multiple inheritence

class whatsappv1:
    def status(self):
        print("you can upload an image or video as status for 24 hours")

class whatsappv2:
    def status(self):
        print("you can react/reply to the status")

class whatsappv3(whatsappv1,whatsappv2):
    def status(self):
        whatsappv1.status(self)  #it will point towards the status() of the class whatsappv1
        whatsappv2.status(self)  #it will point towards the status() of the class whatsappv2
        print("you can like the status and add the song")

print('-------------user-1--------------')
user1=whatsappv1()
user1.status()

print('-------------user-2--------------')
user2=whatsappv2()
user2.status()   

print('-------------user-3--------------')
user3=whatsappv3()
user3.status()


