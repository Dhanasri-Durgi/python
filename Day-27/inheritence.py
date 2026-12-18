#Single inheritence -- extracting features from parent class to the child class

'''class whatsappv1:
    def messages(self):
        print("You can send messages")

class whatsappv2(whatsappv1):
    def audiocalls(self):
        print("You can call to the people")

print("-----------user-1---------------")
user1=whatsappv1()
user1.messages()

print("-----------user-2---------------")
user2=whatsappv2()
user2.messages()
user2.audiocalls()'''

#Multi-level inheritence -- here we have 3 classes parent, child and grandchild

'''class whatsappv1:
    def messages(self):
        print("You can send messages")

class whatsappv2(whatsappv1):
    def audiocalls(self):
        print("You can call to the people")

class whatsappv3(whatsappv2):
    def videocalls(self):
        print("you can make videocalls")

print("-----------user-1---------------")
user1=whatsappv1()
user1.messages()

print("-----------user-2---------------")
user2=whatsappv2()
user2.messages()
user2.audiocalls()

print("-----------user-3---------------")
user3=whatsappv3()
user3.messages()
user3.audiocalls()
user3.videocalls()
'''


#Multiple inheritence -- here we have 1 child and many parents

'''class whatsappv1:
    def messages(self):
        print("You can send messages")

class whatsappv2:
    def audiocalls(self):
        print("You can call to the people")

class whatsappv3(whatsappv1,whatsappv2):
    def videocalls(self):
        print("you can make videocalls")

print("-----------user-1---------------")
user1=whatsappv1()
user1.messages()

print("-----------user-2---------------")
user2=whatsappv2()
user2.audiocalls()

print("-----------user-3---------------")
user3=whatsappv3()
user3.messages()
user3.audiocalls()
user3.videocalls()'''

#Hieraricahl inheritance: --here we have 1 parent and multiple childs

'''class whatsappv1:
    def messages(self):
        print("You can send messages")

class whatsappv2(whatsappv1):
    def audiocalls(self):
        print("You can call to the people")

class whatsappv3(whatsappv1):
    def videocalls(self):
        print("you can make videocalls")

print("-----------user-1---------------")
user1=whatsappv1()
user1.messages()

print("-----------user-2---------------")
user2=whatsappv2()
user2.messages()
user2.audiocalls()

print("-----------user-3---------------")
user3=whatsappv3()
user3.messages()
user3.videocalls()'''

#Hybrid inheritence --it is combination of any 2 or more than 2 inheritences

class whatsappv1:
    def messages(self):
        print("You can send messages")

class whatsappv2(whatsappv1):
    def audiocalls(self):
        print("You can call to the people")

class whatsappv3(whatsappv2):
    def videocalls(self):
        print("you can make videocalls")

class whatsappt1:
    def groups(self):
        print("you can create groups")

class whatsappt2:
    def communities(self):
        print("you can create communities")

class whatsappv4(whatsappv3,whatsappt1,whatsappt2):
    def status(self):
        print("your status will exist for 24 hours")

print("-----------user-1---------------")
user1=whatsappv1()
user1.messages()

print("-----------user-2---------------")
user2=whatsappv2()
user2.messages()
user2.audiocalls()

print("-----------user-3---------------")
user3=whatsappv3()
user3.messages()
user3.audiocalls()
user3.videocalls()

print("-----------user-4---------------")
user4=whatsappv4()
user4.messages()
user4.videocalls()
user4.audiocalls()
user4.groups()
user4.communities()
user4.status()

