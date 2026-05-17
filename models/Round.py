import constants
from . import Tile as tl
import random
class Round:

    def __init__(self, roundNum):
        global winds
        self.round_num = roundNum # starts counting from 1
        self.round_wind = constants.winds[(roundNum-1)//4]
        self.round_deck = self.create_and_shuffle_deck()
        self.dora = []
        self.uradora = []
        self.revealed_dora = []
        self.revealed_uradora = [] #This name is stupid lol
        self.dead_wall = []

    def get_round_info(self):
        info = {
            "round_num": self.round_num,
            "round_wind": self.round_wind,
            "round_deck": self.round_deck,
            "dora": self.dora,
            "uradora": self.uradora,
        }
        return info
    
    def create_and_shuffle_deck(self): 
        
        deck = []
        curId = 0
        for suit in constants.suits:
            if suit == "wind":
                for wind in constants.winds:
                    for i in range(4):
                        deck.append(
                            tl.Tile(curId, "wind", wind)
                        )
                        curId += 1
            elif suit == "dragon":
                for dragon in constants.dragons:
                    for i in range(4):
                        deck.append(
                            tl.Tile(curId, "dragon", dragon)
                        )
                        curId += 1
            else:
                for i in range(9):
                    deck += [tl.Tile(curId, suit, i+1), tl.Tile(curId+1, suit, i+1), tl.Tile(curId+2, suit, i+1), tl.Tile(curId+3, suit, i+1)]
                    curId += 4
       # random.shuffle(deck)
        return deck
    
    def draw_tiles(self,amount):
        tiles = self.round_deck[0:amount]
        self.round_deck = self.round_deck[amount:]
        return tiles

    def get_deck(self):
        return self.round_deck

    # To be clear these aren't the dora tiles
    # They're the ones in the wall you know
    def set_dora_and_uradora(self):
        self.dora = self.round_deck[0:5]
        self.revealed_dora = self.dora[0]

        self.uradora = self.round_deck[5:10]
        self.revealed_uradora = self.uradora[0]
        
        self.round_deck = self.round_deck[10:]

    def set_dead_wall(self):
        self.dead_wall = self.round_deck[0:4]
        self.round_deck = self.round_deck[4:]

    def get_dora_and_uradora(self, uradora=False):
        return (self.dora, self.uradora) if uradora else self.dora

    def get_revealed_dora_and_uradora(self, uradora=False):
        return (self.revealed_dora, self.revealed_uradora) if uradora else self.revealed_dora