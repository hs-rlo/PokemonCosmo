class Pokemon:
    def __init__(self,name,lvl,hp):
        self.name = name
        self.lvl = lvl
        self.hp = hp

    def atK(self,name,typ,power):
        self.name = name
        self.typ = typ
        self.power = power

class Trainer:
    def __init__(self, name, money):
        self.name = name
        self.money = money

        class Battle:
            def __init__(self,trainer1,trainer2):
                self.trainer1 = trainer1
                self.trainer2 = trainer2


rob = Trainer("Rob",20000)

print(rob)