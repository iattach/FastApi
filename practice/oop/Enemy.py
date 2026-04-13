import random
class Enemy:
    # type_of_enemy  : str
    # health_points : int = 10
    # attack_damage : int = 1

    # def __init__(self): # automatically created if no constructor is created
    #     print("Enemy is created")

    def __init__(self, type_of_enemy, health_points = 10, attack_damage = 1):
        self.__type_of_enemy = type_of_enemy
        self.health_points = health_points
        self.attack_damage = attack_damage

    def talk(self):
        print(f"I am enemy {self.__type_of_enemy}")

    def walk_forward(self):
        print(f"{self.__type_of_enemy} moves closer to you")

    def attack(self):
        print(f'{self.__type_of_enemy} attacks for {self.attack_damage} damage')

    def get_type_of_enemy(self):
        return self.__type_of_enemy
    
    def special_attack(self):
        print('Enemy no special attack')