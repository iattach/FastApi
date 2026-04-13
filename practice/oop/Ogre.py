from practice.oop.Enemy import *
import random
class Ogre(Enemy):
    def __init__(self, health, attack):
        super().__init__(type_of_enemy='Ogre',health_points=health, attack_damage=attack)

    def talk(self):
        print("Ogre is doing something")

    def special_attack(self):
        did_special_attach_work = random.random() < .2
        if did_special_attach_work:
            self.health_points+=4
            print('Ogre is special attacking')
            