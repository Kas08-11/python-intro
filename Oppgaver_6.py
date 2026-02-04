class player:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0

    def is_alive(self):
        return self.hp > 0
    
attacker = player("hero", 20)
defender = player("goblin", 15)

skade = 5

for runde in range(1, 4):
    print(f"runde {runde}:")
    defender.take_damage(skade)
    print(f"{defender.name} har {defender.hp} HP igjen. Alive: {defender.is_alive()}")
    print("")
