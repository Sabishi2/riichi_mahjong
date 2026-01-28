from models.GameManager import *
from models.Player import *
from models.Round import *
from models.Tile import *

import time
def get_goated_deck(seven_pairs=False, thirteen_orphans=False):
    if seven_pairs:
        goated_start = (
            (36, "a_bead", 1),
            (40, "a_bead", 1),
            (41, "a_bead", 2),
            (42, "a_bead", 2),
            (72, "letter", 1),
            (73, "letter", 1),
            (108, "wind", "east"),
            (109, "wind", "east"),
            (116, "wind", "west"),
            (117, "wind", "west"),
            (133, "dragon", "R_D"),
            (134, "dragon", "R_D"),
            (135, "dragon", "R_D"),
        )
    elif thirteen_orphans:
        goated_start = (
            (0, "bamboo", 1),
            (32, "bamboo", 9),
            (36, "a_bead", 1),
            (68, "a_bead", 9),
            (72, "letter", 1),
            (104, "letter", 9),
            (108, "wind", "east"),
            (112, "wind", "south"),
            (116, "wind", "west"),
            (120, "wind", "north"),
            (124, "dragon", "W_D"),
            (128, "dragon", "G_D"),
            (132, "dragon", "R_D"),
        )
    else:
        goated_start = (
            (36, "a_bead", 1),
            (40, "a_bead", 1),
            (41, "a_bead", 2),
            (47, "a_bead", 4),
            (72, "letter", 1),
            (76, "letter", 2),
            (80, "letter", 3),
            (108, "wind", "east"),
            (109, "wind", "east"),
            (110, "wind", "east"),
            (133, "dragon", "R_D"),
            (134, "dragon", "R_D"),
            (135, "dragon", "R_D"),
        )
    deck = []
    for goat in goated_start:
        deck.append(Tile(goat[0], goat[1], goat[2]))
    return deck

roun = Round(1)
p1 = Player(1, "east")
p1.set_deck(
    get_goated_deck(seven_pairs=False, thirteen_orphans=False)
)


drawn_tile = roun.draw_tiles(1)[0]
#drawn_tile = Tile(38, "a_bead", 1)
p1.print_deck(
    p1.get_deck() + [drawn_tile]
)


def cpk_list_attempt():
    def print_chii_pon_list(cpklist):
        print("Chii: ")
        for item in cpklist[0]:
            for tile in item:
                print(tile.get_suit(), tile.get_name(), end=", ")
            print()
        print()
        print("Pon: ")
        for item in cpklist[1]:
            for tile in item:
                print(tile.get_suit(), tile.get_name(), end=", ")
            print()
        print()
        print("Kan: ")
        for item in cpklist[2]:
            for tile in item:
                print(tile.get_suit(), tile.get_name(), end=", ")
            print()

   
    #p1.print_deck()

    """
    for i in range(1,len(deck)):
        print(f"{i+1}:{p1.match_two_tiles(deck[0], deck[i])}")
    """
    print(drawn_tile.get_suit(), drawn_tile.get_name())

    p1.print_deck(p1.get_ordered_deck()[drawn_tile.get_suit()])
    print_chii_pon_list(
        p1.chii_pon_kan_check(drawn_tile)
    )

def tenpai_check_fun():
    p1.tenpai_check(drawn_tile, True)

start_time = time.time()

#p1.print_deck(
    #roun.get_deck()
#)
tenpai_check_fun()
#print(p1.get_yaku_status_as_int_list())

print("My program took", time.time_ns() - start_time, "to run")

