import random
import time

class Character:
    # 1. The Constructor (The Birth Certificate)
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.max_hp = hp
        self.current_hp = hp
        self.attack_power = attack_power
        self.inventory = []

    # 2. Methods (Actions anyone can do)
    def is_alive(self):
        return self.current_hp > 0

    def take_damage(self, damage):
        self.current_hp -= damage
        if self.current_hp < 0:
            self.current_hp = 0
        print(f"   >> {self.name} took {damage} dmg! (HP: {self.current_hp}/{self.max_hp})")

    def add_item(self, item):
        self.inventory.append(item)
        print(f"📦 {self.name} picked up {item}!")

    def use_item(self, item):
        if item in self.inventory:
            # We will handle the logic in the Game Loop or Hero class
            self.inventory.remove(item)
            return True # Successfully used
        else:
            print(f"❌ You don't have a {item}!")
            return False        

    # 3. The Placeholder (Polymorphism Setup)
    # Every child MUST overwrite this, or they are just a generic blob.
    def attack(self, target):
        raise NotImplementedError("Subclasses must implement attack()")
# --- THE HERO ---
class Hero(Character):
    def __init__(self, name, hp, attack_power, mana):
        # Call the Parent's constructor (super) to set up the basics
        super().__init__(name, hp, attack_power) 
        self.mana = mana
        self.max_mana = mana

    # OVERRIDE: The Hero has a special attack logic
    def attack(self, target):
        # 30% chance to do a Critical Hit (Double Damage)
        crit_chance = random.randint(1, 10)
        
        if crit_chance > 7:
            damage = self.attack_power * 2
            print(f"⚔️  CRITICAL HIT! {self.name} smashes {target.name}!")
        else:
            damage = self.attack_power
            print(f"⚔️  {self.name} attacks {target.name}...")
            
        target.take_damage(damage)

    def heal(self):
        if self.mana >= 10:
            heal_amount = 30
            self.current_hp += heal_amount
            self.mana -= 10
            if self.current_hp > self.max_hp: self.current_hp = self.max_hp
            print(f"✨ {self.name} casts Heal! (+{heal_amount} HP)")
        else:
            print(f"❌ Not enough mana to heal!")

    def use_spell(self,target):
        damage = self.attack_power*3
        if self.use_item("Spell") == True:
        
            print(f"Hero did {damage} damage to monster using spell")
            target.take_damage(self.attack_power*3)
        else:
            print("Item not available")    
        
         

# --- THE MONSTER ---
class Monster(Character):
    def __init__(self, name, hp, attack_power, monster_type):
        super().__init__(name, hp, attack_power)
        self.type = monster_type # e.g., "Undead", "Beast"
           
    def use_fire(self,target):
        
            damage = self.attack_power * 3
            print(f"⚔️  CRITICAL HIT! {self.name}  releases fire at {target.name}!")
            target.take_damage(damage)    

    # OVERRIDE: Monsters are dumb, they just hit random values
    def attack(self, target):
        # Variance: Damage is +/- 20% of base power
         crit_chance = random.randint(1, 10)
        
         if crit_chance > 7:
            self.use_fire(target)
         else:   
            variance = int(self.attack_power * 0.2)
            damage = random.randint(self.attack_power - variance, self.attack_power + variance)
            print(f"🔥 The {self.name} lunges at {target.name}!")
            target.take_damage(damage)
          
            
       
        

        
             

def battle_loop(player, enemy):
    print(f"\n--- BATTLE START: {player.name} VS {enemy.name} ---\n")
    
    turn = 1
    while player.is_alive() and enemy.is_alive():
        print(f"\n[TURN {turn}]")
        print(f"{player.name} HP: {player.current_hp} | MP: {player.mana}")
        print(f"{enemy.name} HP: {enemy.current_hp}")
        
        # --- PLAYER TURN ---
        action = input("Choose Action: (1) Attack :  (2) Heal :   (3)Spell : ")
        
        if action == "1":
            player.attack(enemy)
        elif action == "2":
            player.heal()
        elif action == '3':
            player.use_spell(enemy) 
        else:
            print("Invalid command! You stumbled and lost your turn.")

        if not enemy.is_alive():
            print(f"\n🏆 VICTORY! {enemy.name} was defeated!")
            break

        # --- ENEMY TURN (Automatic) ---
        time.sleep(1) # Add suspense
        enemy.attack(player)
        
        if not player.is_alive():
            print(f"\n💀 GAME OVER. {player.name} has fallen...")
            break
            
        turn += 1
        time.sleep(1)

# --- RUN THE GAME ---
if __name__ == "__main__":
    # Create Objects (Instances)
    my_hero = Hero("Aragorn", hp=100, attack_power=15, mana=50)
    my_enemy = Monster("Orc Berserker", hp=80, attack_power=18, monster_type="Orc")
    my_hero.add_item("Spell")

    # Start Fight
    battle_loop(my_hero, my_enemy)            