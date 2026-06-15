#Objective: Implement the Singleton Design Pattern, which ensures that a class has only one instance and provides a global point of access to it.

#What is a Singleton Pattern?
#          The Singleton Pattern is a creational design pattern that restricts the instantiation of a class to a single object.

#Use Cases:
#        Database connections
#        Configuration settings
#        Logging services
#        Caching mechanisms
#Python Code:

class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("Creating the instance...")
            cls._instance = super().__new__(cls)
        return cls._instance

# Creating objects
obj1 = Singleton()
obj2 = Singleton()

# Checking whether both references point to the same object
print(obj1 is obj2)
