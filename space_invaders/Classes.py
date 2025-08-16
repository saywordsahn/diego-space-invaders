

class Gun:

    def __init__(self):
        self.name = 'AK-47'
        self.durability = 100
        self.attack_damage = 20
        self.price = '70 gold'
        self.range = '120ft'
        self.chamber = []

    def pick_up_amunition(self, item):
        self.chamber.append(item)

h1 = Gun()

print('Gold pouch:', h1.price)
h1.pick_up_amunition('40')
print('+ ', h1.chamber, ' bullets')

class BookA:
    def __init__(self, name, Author, date):
        self.name = name
        self.Author = Author
        self.publication = date

    def print_info(self):
        print(self.name + ' - ' + self.Author + ' (' + self.publication + ')')

B1 = BookA('Bleach', 'Tite Kubo', '2001')
B1.print_info()

B2 = BookA('Naruto', 'Masashi Kishimoto', '1999')
B2.print_info()

B3 = BookA('One Piece', 'Eiichiro Oda', '1997')
B3.print_info()