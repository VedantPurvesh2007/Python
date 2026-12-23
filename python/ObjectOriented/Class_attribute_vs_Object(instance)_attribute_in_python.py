# Class Attributes vs Instance Attributes


'''
1.Class Attributes:

- Shared Across All Instances: The same value is shared by all objects (instances) of the class.

-Accessed via Class or Instance: Can be accessed using either the class name or any instance of the class.

-Use Cases: Useful for constants or data that should be the same across all instances.

2.Instance Attributes:

-Unique to Each Instance: Each object (instance) has its own copy of the attribute.

-Accessed via Instance Only: Must be accessed through an instance of the class.

-Use Cases: Ideal for data that varies between instances.
'''

# EXAMPLE OF CLASS ATTRIBUTES..

# Class Attributes vs Instance Attributes

# EXAMPLE OF CLASS ATTRIBUTES..

class Friend:
    name = 'Vedant'
    name2 = 'Kaushal'

# Accessing class attributes
print('ACCESSING CLASS ATTRIBUTES:')
print(f'FRIEND NAME1 -> {Friend.name}')
print(f'FRIEND NAME2 -> {Friend.name2}')

# Creating instances
friend1 = Friend()
friend2 = Friend()

print('\nACCESSING CLASS ATTRIBUTES THROUGH INSTANCES:')
print(f'FRIEND1 NAME1 -> {friend1.name}')
print(f'FRIEND2 NAME1 -> {friend2.name}')

# Modifying class attribute affects all instances
Friend.name = 'John'
print('\nAFTER MODIFYING CLASS ATTRIBUTE:')
print(f'FRIEND1 NAME -> {friend1.name}')
print(f'FRIEND2 NAME -> {friend2.name}')


# After modifying 'class attribute' through one instance(object) then it will affect to other instance(objects)

friend3 = Friend
friend3.name = "radha"

print('\nAFTER MODFYING "CLASS ATTRIBUTE" THROUGH ONE INSTANCE IT WILL AFFECT TO OTHER INSTANCE')
print(f'friend3 -> name : {friend3.name}')
print(f'friend2 -> name : {friend2.name}')

print('-----------------------------------------------------------------------------------------------------------------------------------------------')

# EXAMPLE OF INSTANCE ATTRIBUTES..

class FriendShip:
    def __init__(self, friend1, friend2):
        self.friend1 = friend1
        self.friend2 = friend2

# Creating instances
member1 = FriendShip('Vedant', 'Kaushal')
member2 = FriendShip('John', 'Doe')

print('ACCESSING INSTANCE ATTRIBUTES:')
print(f'MEMBER1 FRIEND1 -> {member1.friend1}')
print(f'MEMBER1 FRIEND2 -> {member1.friend2}')
print(f'MEMBER2 FRIEND1 -> {member2.friend1}')
print(f'MEMBER2 FRIEND2 -> {member2.friend2}')

# Modifying instance attributes does not affect other instances
member1.friend1 = 'Jane'
print('\nAFTER MODIFYING MEMBER1 ATTRIBUTES:')
print(f'MEMBER1 FRIEND1 -> {member1.friend1}')
print(f'MEMBER2 FRIEND2 -> {member2.friend1}')

print('-----------------------------------------------------------------------------------------------------------------------------------------------')

class Nityabhihar:
    def vanshi(self,vansh):
        self.vansh = vansh
        
a = Nityabhihar()
a.vanshi("Hit sajniju..")
print(a.vansh)

b = Nityabhihar()
b.vanshi("Harivansh Mahaprabhu..")
print(b.vansh) # Same behaviour of constructor attribute..