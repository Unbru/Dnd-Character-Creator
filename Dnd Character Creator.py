# classes
class fighter_class:
    type = "fighter"
    gp = 25
    gear = "longsword"

    def __init__(self, name, species):
        self.name = name
        self.species = species


class monk_class:
    type = "monk"
    gp = 5
    gear = "bostaff"

    def __init__(self, name, species):
        self.name = name
        self.species = species


class wizard_class:
    type = "wizard"
    gp = 30
    gear = "spellbook"

    def __init__(self, name, species):
        self.name = name
        self.species = species

# user input to class attribute
class_chosen = str(input("What class?: "))
if class_chosen == "fighter":
    class_chosen = fighter_class
if class_chosen == "monk":
    class_chosen = monk_class
if class_chosen == "wizard":
    class_chosen = wizard_class
name_chosen = str(input("Name?: "))
species_chosen = str(input("Which species?: "))

character4 = class_chosen(name_chosen, species_chosen)

# print chosen character
print(f"My name is {character4.name}, and I am a {character4.species} {class_chosen.type}. \
I have {class_chosen.gp} gold pieces and a {class_chosen.gear}.")