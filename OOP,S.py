class Person: #class bnaya
    def __init__(self,name,age,location,cast):  # __init_ method
        self.name = name
        self.age = age
        self.location = location
        self.cast = cast
    def person_details(self):
        print(f"my name is {self.name},{self.age} years old and i am from {self.location} and cast is {self.cast}")
cast1="mourya"
cast2="pussy"
person1 = Person('rohit',21,'jhunjhunu' , cast1)
#print(person1.name,person1.age)
person2 = Person('pussy arun',25,'jaipur' , cast2)
#person1.person_details()
#person2.person_details()
#print(person2.name,person2.age)
"""person2.person_details()
person1.person_details()
print(person1.age)
print(person2.age)
print(person1.location)
print(person1.__dict__)
print(person2.__dict__)
print(person1.age)
print(person2.cast)

person1.age = 30
print(person1.age)"""

##features od OOPs
"""
Abstraction
Encapsulation
Inheritance
Polymorphism
"""

#Abstraction
"""class Person: #class bnaya
    def __init__(self,name,age,location,cast):  # __init_ method
        self.name = name
        self.age = age
        self.location = location
        self.cast = cast
    def person_details(self):
        print(f"my name is {self.name},{self.age} years old and i am from {self.location} and cast is {self.cast}")
cast1="mourya"
cast2="pussy"
person1 = Person('rohit',21,'jhunjhunu' , cast1)
#print(person1.name,person1.age)
person2 = Person('pussy arun',25,'jaipur' , cast2)
person1.person_details() # it is  Abstrection method in which user dont know or user ko nahi pta h ki iske(person.detail) ander kya h"""

#Encapsulation
"""class Person: #class bnaya
    def __init__(self,name,age,location,cast):  # __init_ method
        self.name = name
        self.age = age
        self.__location = location
        self.cast = cast
    def get_location(self):
        return self.__location
    def person_details(self):
        print(f"my name is {self.name},{self.age} years old and i am from {self.location} and cast is {self.cast}")
cast1="mourya"
cast2="pussy"
person1 = Person('rohit',21,'jhunjhunu' , cast1)
#print(person1.name,person1.age)
person2 = Person('pussy arun',25,'jaipur' , cast2)
#person1.person_details()
#print(person1.__location)
print(person1.get_location())"""

#inheritance
class Children(Person):
    def __init__(self,name,age,location,cast,ward_no):
        super().__init__(name, age, location, cast)
        self.ward_no = ward_no
    def person_details(self):
        print(f" my name is {self.name} ,{self.age} years old and i am from {self.location} in ward_no {self.ward_no} and cast is {self.cast}")

child1=Children('rohit',21,'jhunjhunu' , cast1,ward_no=17)
print(child1.ward_no)
child1.person_details()
person2.person_details()



#Polymorphism