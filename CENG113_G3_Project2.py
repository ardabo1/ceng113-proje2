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
        "Weapons": weapons,
    }
    return robot

def calculate_distance(x1, y1, x2, y2):
    x = x1-x2
    y = y1-y2
    distance = (x**2 + y**2)**(1/2)
    return distance

def  move_robot(robot, new_x, new_y, battlefield):
    #bottlefield dan düşebilir bununla ilgili bir şart yok
    #uzaklığın speed den düşük olup olmadığını kontrol edecek ve büyükse false vereceğiz

    distance = calculate_distance(robot["CurrentX"], robot["CurrentY"], new_x, new_y)
    if distance==0:
        return False
    elif distance <= robot["Speed"]:
        #eğer o koordinatta canlı bir robotla doluysa da false döndüreceğiz
        for other_robot in get_active_robots(battlefield):
            if other_robot != robot and other_robot["CurrentX"] == new_x and other_robot["CurrentY"] == new_y:
                return False
        robot["CurrentX"] = new_x
        robot["CurrentY"] = new_y
        return True
    else:
        return False

def take_damage(robot, damage):
    
    M = 0.75 * robot["CurrentArmor"] / robot["MaxArmor"]                    # Calculate the mitigation rate
    absorbed_damage = min(robot["CurrentShield"] , damage)                  # Calculate the absorbed damage
    remaining_damage = damage - absorbed_damage                             # Calculate the remaining damage
    armor_damage = 0.5 * remaining_damage                                   # Calculate the armor damage
    hull_damage = remaining_damage * (1 - M)                                # Calculate the hull damage
    
    robot["CurrentShield"] -= absorbed_damage                               # Update the current shield of the robot
    robot["CurrentArmor"] = max(robot["CurrentArmor"] - armor_damage , 0)   # Update the current armor of the robot
    robot["CurrentHealth"] = max(robot["CurrentHealth"] - hull_damage, 0)   # Update the current health of the robot
    
def fire_weapon(attacker, target_x, target_y, weapon_index, battlefield):
    
    if weapon_index < 0 or weapon_index > 1:                                # Attempt is invalid if weapon doesn't exist
        return "INVALID"
    elif target_x < 0 or target_x >= battlefield["Width"]:                  # Attempt is invalid if targeted tile is out of the battlefield in X direction
        return "INVALID"
    elif target_y <0 or target_y >= battlefield["Height"]:                  # Attempt is invalid if targeted tile is out of the battlefield in Y direction
        return "INVALID"
    
    weapon = attacker["Weapons"][weapon_index]
    distance = calculate_distance(attacker["CurrentX"], attacker["CurrentY"], target_x, target_y)
    
    if distance > weapon["Range"]:                                          # Attempt is invalid if targeted tile is out of range of weapon
        return "INVALID"

    hit_decider = random.random()
    
    if hit_decider >= weapon["HitProbability"]:                             # Shot is missed if the decider is out HitProbability range
        return "MISS"
    else:
        for robot in get_active_robots(battlefield):                        # Shot is hit if the targeted tile contains an active robot
            if robot["CurrentX"] == target_x and robot["CurrentY"] == target_y:
                take_damage(robot,weapon["Damage"])
                return "HIT"
    return "EMPTY"                                                          

def is_eliminated(robot, battlefield):
    
    if robot["CurrentHealth"] <= 0:                                         # Is the robot intact
        return True
    elif robot["CurrentX"] >= battlefield["Width"] or robot["CurrentX"] <0: # Is the robot inside the battlefield
        return True
    elif robot["CurrentY"] >= battlefield["Height"] or robot["CurrentY"] < 0:
        return True
    else:
        return False
    
def get_active_robots(battlefield):
    active_robots = []
    for robot in battlefield["Robots"]: 
        if not is_eliminated(robot, battlefield):
            active_robots.append(robot)     
    return active_robots

def print_battlefield(battlefield):
    print(f"\n --- Round {battlefield['CurrentRound']} ---")
    active_robots = get_active_robots(battlefield)
    for y in range(battlefield["Height"],-1,-1):
        row=""
        for x in range(battlefield["Width"]):
            cell="[]"
            for robot in active_robots:
                if robot["CurrentX"] == x and robot["CurrentY"] == y:
                    if robot["Controller"]=="Player":
                        cell="[P]"
                    else:
                        cell="[A]"
                    break
            row+=cell
        print(row)        

def player_turn(robot, battlefield):
    pass

def ai_turn(robot, battlefield):

    enemies = []

    for other in get_active_robots(battlefield): #if the robot is not in the team it appends it to the enemy list
        if other["Team"] != robot["Team"]:
            enemies.append(other)

    usable = [] #we will ad the usable weapons which the ranges are enough

    for i in range(len(robot["Weapons"])):
        weapon = robot["Weapons"][i]

        for enemy in enemies:
            distance = calculate_distance(robot["CurrentX"], robot["CurrentY"], enemy["CurrentX"], enemy["CurrentY"])
            
            if distance <= weapon["Range"] and i not in usable:
                usable.append(i)

    if len(usable) > 0: #we will choose appropriate weapons and shoot with it
        weapon_index = random.choice(usable)
        weapon = robot["Weapons"][weapon_index]

        targets = []

        for enemy in enemies:
            distance = calculate_distance(robot["CurrentX"], robot["CurrentY"], enemy["CurrentX"], enemy["CurrentY"])
            if distance <= weapon["Range"]:
                targets.append(enemy)

        target = random.choice(targets)
        fire_weapon(robot, target["CurrentX"], target["CurrentY"], weapon_index, battlefield)
        return
    
    if len(enemies) == 0:
        return
    
    nearest = enemies[0]
    nearest_distance = calculate_distance(robot["CurrentX"], robot["CurrentY"], nearest["CurrentX"], nearest["CurrentY"])
    
    for enemy in enemies:
        distance = calculate_distance(robot["CurrentX"], robot["CurrentY"], enemy["CurrentX"], enemy["CurrentY"])
        if distance < nearest_distance:
            nearest = enemy
            nearest_distance = distance

    step_x = 0
    if nearest["CurrentX"] > robot["CurrentX"]:
        step_x = 1
    elif nearest["CurrentX"] < robot["CurrentX"]:
        step_x = -1

    step_y = 0
    if nearest["CurrentY"] > robot["CurrentY"]:
        step_y = 1
    elif nearest["CurrentY"] < robot["CurrentY"]:
        step_y = -1

    new_x = robot["CurrentX"] + step_x
    new_y = robot["CurrentY"] + step_y

    if 0 <= new_x < battlefield["Width"] and 0 <= new_y < battlefield["Height"]: #we shouldnt go out of our battlefield
        move_robot(robot, new_x, new_y, battlefield)


def check_game_status(battlefield, player_robot):
    teams = []
    if is_eliminated(player_robot, battlefield): #checks if we are eliminated
        return "PLAYER_DEFEAT"
    for robot in get_active_robots(battlefield): #checks every robot that survived
        if robot["Team"] not in teams:
            teams.append(robot["Team"])
    if len(teams) == 1: #if only 1 team survived (won)
        if teams[0] == player_robot["Team"]: 
            return "PLAYER_VICTORY"
        else:
            return "PLAYER_DEFEAT"
    if len(teams) == 0: #means nobody survived it's a draw
        return "DRAW"
    if battlefield["CurrentRound"] > 30: #to not make the game infinite we return draw
        return "DRAW"
    return None
    
def run_simulation():
    pass
