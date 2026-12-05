same = "sam ultmaan"
age = 24
sex = 'gay'
wealth = 5
is_happy = False

type(same)

print(same)

print(type(age))

print(is_happy)

name = "bruce wayne "
age = "56"
print(f'{name} is batman whoes age is {age}')


def zero():
    print("null batman ")


zero()

def all (name):
    
    print(f"hello {name}")

all("alex harmozi")


def get_greeting(email, name="hey you "):
    print(f"Hello {name}, welcome! You've registered your email: {email}")


get_greeting("barewolf@gmail.com","bare wolf")

get_greeting("potbox@gmail.com")





def get_punched(health, armor = 0):
    damage = 50 - armor
    return health - damage


def get_slashed(health, armor =0):
    damage = 100 - armor 
    return health - damage


# Don't touch below this line


def test(health, armor):
    print(f"Running tests for health {health} and armor {armor}")
    print("========================================")
    print(f"Health: {health}, Armor: {armor}")
    print(f"Health after punch: {get_punched(health, armor)}")
    print("----------------------------------------")
    print(f"Health: {health}, Armor: {armor}")
    print(f"Health after slash: {get_slashed(health, armor)}")
    print("----------------------------------------")
    print(f"Health: {health}, Armor: no armor!")
    print(f"Health after slash: {get_slashed(health)}")
    print("----------------------------------------")
    print(f"Health: {health}, Armor: no armor!")
    print(f"Health after punch: {get_punched(health)}")
    print("----------------------------------------\n")


test(400, 5)
test(300, 3)
test(200, 1)
