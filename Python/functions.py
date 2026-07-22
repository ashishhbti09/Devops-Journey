# reusability
# modularity
# scoping


def ashish():
    '''Display a Hi message to user'''
    print('Hi')

ashish()

"""
parameters - placeholders for the values
argumentns - the value which we are going to pass like ashish
"""

def ashish(name):
    '''Display a Hi message to user'''
    print('Hi', name)

ashish("Gaurik")  ## Gaurik is a argument
ashish("Alpana")

# positional argument
def ashish(name, city):
    '''Display a Hi message to user'''
    print(f'welcome {name} to the {city}')

ashish("Gaurik", "Ghaziabad")  ## Gaurik is a argument
ashish("Alpana", "Gurugram")

# keyboard argument

def ashish(name, city):
    '''Display a Hi message to user'''
    print(f'welcome {name} to the {city}')

ashish(name="Gaurik", city="Ghaziabad")  ## Gaurik is a argument
ashish(name="Alpana", city="Gurugram")

# defalt argument

def ashish(name="Gaurik", city="Ghaziabad"):
    '''Display a Hi message to user'''
    print(f'welcome {name} to the {city}')

ashish()  ## Gaurik is a argument

def ashish(name="Gaurik", city="Ghaziabad"):
    '''Display a Hi message to user'''
    print(f'welcome {name} to the {city}')
ashish(name="Alpana", city="Gurugram")

########## Decorator function
"""
burger - Function
extra cheese - extra feature

main function > function add
without changing the main fuction code 

"""

def my_decorator(func):
    def wrapper():
        print("something is happening before the function is called")
        func()
        print("Something is happening after the function is called")
    return wrapper
@my_decorator
def say_hello():
    print("Hello")

say_hello()
