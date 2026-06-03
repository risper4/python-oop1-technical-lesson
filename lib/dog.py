# Dog model goes here
class Dog :
    def __init__(self, name, breed, age, last_checkup = None):
        self.name = name
        self.breed = breed
        self.age = age
        self.last_checkup = last_checkup

    def checkup(self, date) :
        print(f'Last {self.name} check-up : {date}')
        self.last_checkup = date

    def birthday_celebration(self) :
        self.age += 1
        print(f'{self.name} is turning {self.age}')

    def get_age(self) :
        return self._age
    def set_age(self, value) :
        if type(value) is int and 0 <= value :
            self._age = value
        else :
            print('Invalid age')

    age = property(get_age, set_age)


fido = Dog('Fido', 'Golden Retriever', 3, '05/22/2022')
clifford = Dog('Clifford', 'Bigred', 2)

print(fido.age)
fido.birthday_celebration()
print(fido.age)

print(clifford.last_checkup)
clifford.checkup('03/02/2024')
print(clifford.last_checkup)