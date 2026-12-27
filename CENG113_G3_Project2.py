# İnci Behiye Sarıyar 330201028
# Arda Furkan Akat Kul 330201076
# Egemen Ölmez 330201032
# Muharrem Köse 330201042
import random

def create_battlefield(width, height): # Done!
    battlefield = {
        "Width" : width,
        "Height" : height,
        "Robots" : [],
        "CurrentRound" : 1,
    }
    return battlefield

def create_robot(name, team, controller, x, y, weapons):
    robot = {
        "Name": name,
        "Team": team,
        "Controller": controller,
        "MaxHealth": 1000,
        "CurrentHealth": 1000,
        "MaxArmor": 500,
        "CurrentArmor": 500,
        "MaxShield": 300,
        "CurrentShield": 300,
        "Speed": 2,
        "CurrentX": x,
        "CurrentY": y,
        "Weapons": [], #Bunu doldurak :
    }
    return robot

def calculate_distance(x1, y1, x2, y2):
    x = x1-x2
    y = y1-y2
    distance = (x**2 + y**2)**(1/2)
    return distance

def  move_robot(robot, new_x, new_y, battlefield):
    pass
def take_damage(robot, damage):
    pass
def fire_weapon(attacker, target_x, target_y, weapon_index, battlefield):
    pass
def is_eliminated(robot, battlefield):
    pass
def get_active_robots(battlefield):
    pass
def print_battlefield(battlefield):
    pass
def player_turn(robot, battlefield):
    pass
def ai_turn(robot, battlefield):
    pass
def check_game_status(battlefield, player_robot):
    pass
def run_simulation():
    pass

