import models.GameManager as gm

game_manager = gm.GameManager()
game_manager.print_deck_and_len(game_manager.get_round_deck())


"""
print("-------------dora and uradora---------------")
for dora in game_manager.get_dora_and_uradora(True):
    game_manager.print_deck_and_len(dora)

print("-------------player decks---------------")
for player_deck in game_manager.get_player_decks():
    game_manager.print_deck_and_len(player_deck)
    

print("-------------round deck---------------")
game_manager.print_deck_and_len(
    game_manager.get_round_deck()
)
"""

"""
Maa -> Bambu, a_helmi, kirjain, i_suunta, l_kaarme
roundinfo = (roundwind, seatwinds, dealer,)
(3*9 + 4 winds + 3 dragons)*4 = 136 nappulaa total
dora 5 uradora 5 = 10
126 käytössä pelaajille
alkuun 4*13 kaikille = 52
deckissä 74
kierroksia myös 74?  

Some terminology:
Set = either a pair, triplet or series of tiles
unfinished set = a set that is one tile off
Hand = All the tiles of a player

"""