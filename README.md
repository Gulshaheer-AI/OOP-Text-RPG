# ⚔️ Python OOP Text-Based RPG

A terminal-based role-playing game engine built entirely in Python. 

This project was developed to demonstrate core Object-Oriented Programming (OOP) principles, including class inheritance, method overriding (polymorphism), and state encapsulation. It features a fully functional turn-based battle system with randomized critical hits, mana-based abilities, and an inventory system.

## 🚀 Key Features
* **OOP Architecture:** Utilizes a parent `Character` class with specialized `Hero` and `Monster` child classes.
* **Turn-Based Combat Loop:** A responsive battle sequence that tracks entity health states, mana, and turn order.
* **Polymorphic Abilities:** The core `attack()` method behaves dynamically based on the class instance, allowing for unique critical hit logic for heroes and randomized damage variance for monsters.
* **Inventory & Resource Management:** Encapsulated tracking for HP, Mana (MP), and consumable items (like Spells).

## 🛠️ Technology Stack
| Component | Details |
| :--- | :--- |
| **Language** | Python 3.x |
| **Core Concepts** | Object-Oriented Programming, Polymorphism, Encapsulation |
| **Dependencies** | None (Built exclusively with Python Standard Library) |

## ⚙️ How to Play

### 1. Clone the Repository
```bash
git clone [https://github.com/Gulshaheer-AI/OOP-Text-RPG.git](https://github.com/Gulshaheer-AI/OOP-Text-RPG.git)
cd OOP-Text-RPG
```

### 2. Run the Game
Because this project uses only standard Python libraries (`random`, `time`), no virtual environment or external installations are required. Simply run the script:
```bash
python main.py
```

### 3. Controls
Follow the on-screen terminal prompts during your turn to input your action number:
* `1`: **Attack** (Standard melee strike with a chance for critical damage)
* `2`: **Heal** (Consumes Mana to restore HP)
* `3`: **Spell** (Requires a "Spell" item in your inventory to cast a high-damage attack)

## 👨‍💻 Author
**Gulshaheer Aslam**
* AI & Backend Development Student
* [LinkedIn](www.linkedin.com/in/gulshaheer-aslam-195445254)
