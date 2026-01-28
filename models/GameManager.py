from . import Round as rnd
from . import Player as pl
import constants

class GameManager:
    def __init__(self):
        self.roundNum = 1
        self.players = [pl.Player(1,"east"),pl.Player(2,"south"),pl.Player(3,"west"),pl.Player(4,"north")]
        self.round = rnd.Round(1)
        self.round_init()

    def distribute_tiles_start(self):
        """
        Distribute tiles to all players at the start of the round
        """
        for player in self.players:
            player.set_deck(
                self.round.draw_tiles(13)
            )
    
    def get_dora_and_uradora(self, uradora=False):
        return self.round.get_dora_and_uradora(uradora)

    def get_round_deck(self):
        return self.round.get_deck()

    def get_player_decks(self):
        player_decks = []
        for player in self.players:
            player_decks.append(
                player.get_deck()
            )
        return player_decks
        
    def print_deck_and_len(self, deck):
        for tile in deck:
            print(f"{tile.suit} -> {str(tile.name)} ({tile.id})")
        print(len(deck))  

    def set_dora_and_uradora(self):
        self.round.set_dora_and_uradora()
    
    def swap_rounds(self):
        self.roundNum += 1
        self.round = rnd.Round(self.roundNum)
        self.round_init()

    def round_init(self):
        self.set_dora_and_uradora()
        self.distribute_tiles_start()
        self.round_cycle()

    def round_cycle(self):
        for i in range(len(self.players)):
            self.players[i].add_to_deck(
                self.round.draw_tiles(1)
            )
            self.players[i].player_turn()
            
            for j in range(len(self.players)-1):
                #self.players[i+j]
                pass
