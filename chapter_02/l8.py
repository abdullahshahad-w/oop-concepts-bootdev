def main():
    aragon_brawler = Brawler("Aragorn", 4, 4)
    gimli_brawler = Brawler("Gimli", 2, 7)
    legolas_brawler = Brawler("Legolas", 7, 7)
    frodo_brawler = Brawler("Frodo", 3, 2)

    fight(aragon_brawler, gimli_brawler)
    fight(legolas_brawler, frodo_brawler)


# don't touch below this line


class Brawler:
    def __init__(self, name, speed, strength):
        self.name = name
        self.speed = speed
        self.strength = strength
        self.power = speed * strength


def fight(attacker, defender):
    print(f"{attacker.name}: {attacker.power} power")
    print(f"{defender.name}: {defender.power} power")
    if attacker.power > defender.power:
        print(f"{attacker.name} wins!")
    elif attacker.power < defender.power:
        print(f"{defender.name} wins!")
    else:
        print("It's a tie!")
    print("---------------------------------")


main()
