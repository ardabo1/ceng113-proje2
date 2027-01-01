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
    for y in range(battlefield["Height"]-1,-1,-1):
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
    print(f"\n=== {robot['Name']} turn ===")
    print(f"Location: ({robot['CurrentX']}, {robot['CurrentY']}) | Health: {robot['CurrentHealth']:.0f} | Armor: {robot['CurrentArmor']:.0f} | Shield: {robot['CurrentShield']:.0f}")
    print("Active Enemies:")
    for enemy in get_active_robots(battlefield):
        if enemy["Team"] != robot["Team"]:
            print(f"- {enemy['Name']} at ({enemy['CurrentX']}, {enemy['CurrentY']}) | Health: {enemy['CurrentHealth']:.0f} | Armor: {enemy['CurrentArmor']:.0f} | Shield: {enemy['CurrentShield']:.0f}")
    while True:
        print("\nAction select:")
        print("1 - Move")
        print("2 - Fire")
        print("3 - Pass Turn")
        choice = input("Your choice (1/2/3): ")
        if choice=="1":
            try:
                new_x=int(input("Enter new X coordinate: "))
                new_y=int(input("Enter new Y coordinate: "))
            except ValueError:
                print("Invalid input. Please enter integer coordinates.")
                continue
            if move_robot(robot, new_x, new_y, battlefield):
                    print(f"{robot['Name']} ({new_x}, {new_y}) moved to this location.")
                    break
            else:
                print("Invalid move. Please try again.")

        elif choice=="2":
            print("\n Your Weapons:")
            for i,w in enumerate(robot["Weapons"]):
                print(f"{i}: {w['Name']} (Damage: {w['Damage']}, Range: {w['Range']}, Hit Probability: {w['HitProbability']})")

            try:
                weapon_index=int(input("Select weapon index: "))
                target_x=int(input("Enter target X coordinate: "))
                target_y=int(input("Enter target Y coordinate: "))
            except ValueError:
                print("Invalid input. Please enter integer values.")
                continue

            situation=fire_weapon(robot,target_x,target_y,weapon_index,battlefield)
            if situation=="INVALID":
                print("Invalid action. Please try again.")
            elif situation=="MISS":
                print(f"{robot['Name']} fired at ({target_x}, {target_y}) and missed.")
                break
            elif situation=="HIT":
                print(f"{robot['Name']} fired at ({target_x}, {target_y}) and hit the target.")
                break
            elif situation=="EMPTY":
                print(f"{robot['Name']} fired at ({target_x}, {target_y}) but there was no target.")
                break
        elif choice=="3":
            print(f"{robot['Name']} passed the turn.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")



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
    weapons=[
        {"Name": "Heavy Rotary Cannon", "Damage": 100, "Range": 12, "HitProbability": 0.85},
        {"Name": "Plasma Cannon", "Damage": 250, "Range": 17, "HitProbability": 0.65},
        {"Name": "Thermal Projector", "Damage": 300, "Range": 6, "HitProbability": 0.70},
        {"Name": "Long-Range Laser", "Damage": 200, "Range": 24, "HitProbability": 0.55},
    ]
    battlefield = create_battlefield(20, 20)
    player_name = input("Enter your robot's name: ")
    print("\nWeapons:")
    for i in range(len(weapons)):
        w=weapons[i]
        print(f"{i}: {w['Name']} (Damage: {w['Damage']}, Range: {w['Range']}, Hit Probability: {w['HitProbability']})")
    player_weapons=[]
    index_selected=[]
    while len(player_weapons)<2:
        choice_str=input(f"Please select weapon {len(index_selected)+1}: ")
        if not choice_str.isdigit():
            print("Invalid input. Please enter a number.")
            continue
        choice=int(choice_str)
        if choice<0 or choice>=len(weapons):
            print("Invalid choice. Please select a valid weapon index.")
            continue
        if choice in index_selected:
            print("You have already selected this weapon. Please choose a different one.")
            continue
        index_selected.append(choice)
        player_weapons.append(weapons[choice])

    player_robot = create_robot(player_name, 1, "Player", 2, 10, player_weapons)
    ai_robot_1 = create_robot("AI-Alpha", 2, "AI", 17, 4, random.sample(weapons, 2))
    ai_robot_2 = create_robot("AI-Beta", 2, "AI", 17, 15, random.sample(weapons, 2))
    battlefield["Robots"].append(player_robot)
    battlefield["Robots"].append(ai_robot_1)
    battlefield["Robots"].append(ai_robot_2)
    game_status=None
    while game_status is None:
        for robot in battlefield["Robots"]:
            if is_eliminated(robot, battlefield):
                continue

            if robot["Controller"]=="Player":
                player_turn(robot, battlefield)
            else:
                ai_turn(robot, battlefield)

            game_status=check_game_status(battlefield, player_robot)

            if game_status is not None:
                break
        if game_status is not None:
            break
        print_battlefield(battlefield)
        battlefield["CurrentRound"]+=1
        game_status=check_game_status(battlefield, player_robot)

    print("\n ----Game Over----")
    if game_status=="PLAYER_VICTORY":
        print("Congratulations! You have won the battle!")
    elif game_status== "PLAYER_DEFEAT":
        print("You have been defeated. Better luck next time!")
    elif game_status=="DRAW":
        print("The battle ended in a draw. No team emerged victorious.")

if __name__ == "__main__":
    run_simulation()
