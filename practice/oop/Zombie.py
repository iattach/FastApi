from practice.oop.Enemy import *
import random
class Zombie(Enemy):
    def __init__(self, health, dam):
        super().__init__(type_of_enemy = 'Zombie',health_points = health,attack_damage = dam)

    def talk(self):
        print('*qsDqsdqsdqd....*')

    def spread_disease(self):
        print('zombie is triying to spread infrection')

    def special_attack(self):
        did_special_attach_work = random.random() < .5
        if did_special_attach_work:
            self.health_points+=2
            print('Zombie is special attacking')