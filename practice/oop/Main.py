from practice.oop.Enemy import *
from practice.oop.Zombie import *
from practice.oop.Ogre import * 
from practice.oop.Hero import *
from practice.oop.Weapon import *

def battle(e1:Enemy,e2:Enemy):
    e1.talk()
    e2.talk()

    while e1.health_points > 0 and e2.health_points > 0:
        print('--------')
        e1.special_attack()
        e2.special_attack()
        print(f'{e1.get_type_of_enemy()} : {e1.health_points} HP left')
        print(f'{e2.get_type_of_enemy()} : {e2.health_points} HP left')
        print('--------')
        e2.attack()
        e1.health_points -= e2.attack_damage
        e1.attack()
        e2.health_points -= e1.attack_damage
    
    print('--------')
    if e1.health_points > 0 :
        print(f'{e1.get_type_of_enemy()} wins !')
    else :
        print(f'{e2.get_type_of_enemy()} wins !')

zombie = Zombie(10,1)
ogre = Ogre(20,3)

battle(zombie,ogre)

print(zombie.get_type_of_enemy())
enemy1 = Enemy('Zombie',15,3)

enemy1.type_of_enemy = 'Zombie'
print(enemy1.talk())

print(enemy1.health_points)

print(f' has {enemy1.health_points}')


def hero_battle(hero:Hero,enemy:Enemy):

    while hero.health_points > 0 and enemy.health_points > 0:
        print('--------')
        print(f'hero : {hero.health_points} HP left')
        print(f'{enemy.get_type_of_enemy()} : {enemy.health_points} HP left')
        print('--------')
        enemy.attack()
        hero.health_points -= enemy.attack_damage
        hero.attack()
        enemy.health_points -= hero.attack_damage
    
    print('--------')
    if hero.health_points > 0 :
        print(f'hero wins !')
    else :
        print(f'{enemy.get_type_of_enemy()} wins !')

zombie = Zombie(10,1)
ogre = Ogre(10,1)
hero = Hero(10,1)
weapon = Weapon('Sword',10)
hero.weapon = weapon
hero.equip_weapon()

hero_battle(hero,ogre)