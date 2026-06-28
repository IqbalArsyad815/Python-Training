class Person:
    species = "Homo Sapiens"
    status = "Person"

    def __init__(self, name = "Unnamed", age = 0):
        self.name = name.title()
        self.age = age
        self.animal = []

    def __str__(self):
        return f"This {self.status} name is {self.name} and {self.age} year(s) old"

    def birthday(self):
        self.age += 1
        print(f"Happy birthday {self.name}, you're now {self.age}")

    def text(self, fav):
        fav_text = f"{'.' if fav == '' else '. Your fav is ' + fav}"
        return f"Hi {self.status}, welcome {self.name} age {self.age}{fav_text}"
    
    def greet(self, fav = ''):
        message = self.text(fav)
        print(message)

    def add_animal(self, ann):
        if ann in self.animal:
            print(f"{ann.capitalize()} already {self.name}'s favorite animal")
        else:
            self.animal.append(ann)
            print(f"{ann.capitalize()} is added as {self.name}'s favorite animal")

    def remove_animal(self, ann):
        if ann in self.animal:
            self.animal.remove(ann)
            print(f"{ann.capitalize()} is removed as {self.name}'s favorite animal")
        else:
            print(f"{ann.capitalize()} is not {self.name}'s favorite animal")

    def show_animal(self):
        if len(self.animal) == 0:
            print(f"{self.name} doesn't have favorite animal")
        else:
            print(f"{self.name}'s favorite animal is: ")
            for i in self.animal:
                print(f"- {i}")

def blank(n = 10):
    print('\n' + "=" * n)

blank(50)

p1 = Person("Iqbal", 21)
p2 = Person("Tommy")
p3 = Person()
p1.greet()
print(p1.species)
print(p1.name)
print(p1.age, '\n')

p2.greet()
print(p2.species)
print(p2.name)
print(p2.age, '\n')

p3.greet()
print(p3.species)
print(p3.name)
print(p3.age, '\n')

print(p1)
print(Person.species)
print(Person.status)

blank(50)
Person.species = "Animalia"
p1.name = "iqbal arsyad".title()
p1.city = "Palembang".title()
p2.name = "tommy salim".title()
p2.age = 20
print(Person.species)
print(p1.species)
print(p1.city)

del p1.city

try:
    print(p1.city)
except:
    print("Properties city has been deleted")

blank(50)
p1.birthday()
p1.greet("Indomie")
p2.greet()
print(p1)
print(p2)
print(p3)

blank(50)
p1.show_animal()
p2.show_animal()
p1.add_animal("Dog")
p1.add_animal("Cat")
p2.add_animal("Hamster")
p1.show_animal()
p2.show_animal()
p1.remove_animal("Dog")
p2.remove_animal("Dog")
p1.add_animal("Cat")
p1.show_animal()
p2.show_animal()

blank(50)
class Student(Person):
    status = "Student"

    def __init__(self, name = "Unnamed", age = 0, grade = "C"):
        super().__init__(name, age)
        self.grade = grade

    def target(self, year = 2026):
        print(f"{self.name} will graduate in {year}")

print(p1.status)
print(p1)
print(p2)

s1 = Student("luke", 10, "A")
s1.greet()
print(s1.status)
s1.target(2025)

blank(50)
class Animal:
    status = "Animal"

    def __init__(self, name, sound):
        self.name = name.title()
        self.sound = sound.title()

    def greet(self):
        print(f"Hi {self.status}, welcome {self.name}! {self.sound.capitalize()}")

c1 = Animal("Dog", "Woof woof")

for i in (p1, p2, p3, s1, c1):
    i.greet()

blank(50)
class Teacher(Person):
    status = "Teacher"

    def __init__(self, name, age, salary):
        self._name = name
        self.__age = age
        self.__salary = salary

    def text(self, fav):
        fav_text = f"{'.' if fav == '' else '. Your fav is ' + fav}"
        return f"Hi {self.status}, welcome {self._name} age {self.__age}{fav_text}"
    
    def greet(self, fav = ''):
        message = self.text(fav)
        print(message)

    def set_age(self, a):
        if(a > 0): self.__age = a
        else: print("Age must be positive")
    
    def set_salary(self, a):
        if(a > 0):
            self.__salary = a
            self.__detail()
        else: print("Salary must be positive")

    def __detail(self):
        print(f"This teacher name is {self._name} and {self.__age} year(s) old. His/her salary is {self.__salary}")

t1 = Teacher("Alex", 40, 8000)
t1.greet()
t1.set_age(45)
t1.greet()
t1.set_salary(10000)
print(t1._name)

try:
    print(t1.__salary)
except:
    print("This information is private")
print(f"You forcefully see your own salary: {t1._Teacher__salary}")

blank(50)
class Parent(Person):
    status = "Parent"
    def __init__(self, name = "Unnamed", age = 0, pin = "123456"):
        super().__init__(name, age)
        self.activity = self.activity()
        self.children = []
        self.__pin = pin

    def text(self, fav):
        fav_text = f"{'.' if fav == '' else '. Your fav is ' + fav}"
        return f"Hi {self.status}, welcome {self.name} age {self.age} as {self.activity.name} with pin {self.__tell_pin()}{fav_text} "
    
    def add_child(self, child):
        self.children.append(child)

    def set_pin(self, p):
        if(p == ""): print("Pin can't be empty")
        else:
            self.__pin = p
            print("Pin updated")

    def __tell_pin(self):
        return self.__pin

    class activity:
        def __init__(self, name = "Worker"):
            self.name = name

    class Children:
        status = "Children"
        def __init__(self, parent, secret = "", name="Unnamed", age = 0):
            self.name = name.title()
            self.age = age
            self.parent = parent
            self.__secret = secret

        def set_secret(self, sec):
            self.__secret = sec
            print("I have set my secret")

        def greet(self):
            print(f"This {self.status} name is {self.name} and {self.age} year(s) old.")
            self.__tell_secret()
            print(f"This {self.status} is a child from {self.parent.name} as {self.parent.activity.name}")

        def __tell_secret(self):
            if self.__secret == "":
                print("I don't have a secret")
            else:
                print(f"My secret is {self.__secret}")

par1 = Parent("James", 60)
par1.activity.name = "farmer"
par1.greet()
chi1 = par1.Children(parent = par1, name = "Boy", age = 5)
par1.add_child(chi1)
chi1.greet()
print(chi1.parent.name)
print(par1.children[0].name)

blank(50)
chi1.set_secret("I love to play a game")
chi1.greet()

try:
    print(chi1.__secret)
except:
    print("Your secret is secret")
print(f"You forcefully see your own secret: {chi1._Children__secret}")

try:
    print(par1.children[0].__secret)
except:
    print("Parent can't see their children secret")
print(f"You forcefully see your children secret: {par1.children[0]._Children__secret}")

blank(50)
try:
    print(par1.__pin)
except:
    print("You can't see your own directly")
print(f"You forcefully see your own pin: {par1._Parent__pin}")

try:
    print(chi1.parent.__pin)
except:
    print("You can't see your parent pin")
print(f"You forcefully see your parent pin: {chi1.parent._Parent__pin}")