#Creating a class
class dog():
    #constructor-initialisation function
    def __init__(self,breed1,color1,haslegs1):
        self.breed=breed1
        self.color=color1
        self.haslegs=haslegs1
    def display_info(self):
        print(self.breed)
        print(self.color)
        print(self.haslegs)
    def modify_value(self):
        col1=input("Enter the new color for your dog:")
        self.color=col1
#object creation
dog1=dog("Golden Retriever","Golden",True)
dog1.display_info()
dog1.modify_value()
print("After Updating:")
dog1.display_info()
#dog2=dog("Chihuahua","Brown",True)
#dog2.display_info()
