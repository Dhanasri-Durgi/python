#in encapsulation we have 3 variables namely private,public and protected
#where private variable is represented with double underscore "__"
#protected variable is represented with single underscore "_"

'''class ProfileStatus:
    def __init__(self):
        self.__foryou='a'  #private
        self._forconnections='b'  #protected
        self.foreveryone='c'  #public


    #we can access Private attributes only through the get and set methods
    def get_dp(self):
        return self.__foryou
    def set_dp(self,url):
        self.__foryou=url
        return self.__foryou

    #we can access protected attributes through the properties and these are not methods so we no need to call them using ()

    @property
    def giveaccess(self):
        return self._forconnections
    @giveaccess.setter
    def giveaccess(self,url):
        self._forconnections=url
        return self._forconnections


user=ProfileStatus()
print("Before update:",user.foreveryone)
user.foreveryone="mountains.png"
print("After update:",user.foreveryone)


print("Before update:",user.get_dp())
print("After update:",user.set_dp("Lake.png"))


print("Before update:",user.giveaccess)
user.giveaccess="Hills.png"
print("After update:",user.giveaccess)'''



class Instagram:
    def __init__(self,username,password):
        self.__password=password
        self._post=[]
        self.username=username

    def get_password(self):
        return self.__password
    def set_password(self,newpassword):
        self.__password=newpassword
        return self.__password

    @property
    def accesspost(self):
        return self._post
    @accesspost.setter
    def accesspost(self,newpost):
        self._post.append(newpost)

A=Instagram("Swathi","s@123")
print("Before update:",A.username)
A.username="Dhanasri"
print("After update:",A.username)


print("Before update:",A.get_password())
print("After update:",A.set_password("Dhana@123"))

print("Before update:",A.accesspost)
A.accesspost="Mountains.png"
A.accesspost="Beach.png"
A.accesspost="Hills.png"
print("After update:",A.accesspost)
