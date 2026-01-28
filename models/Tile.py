import constants
class Tile:

    def __init__(self, id, suit="", name=""):
        self.id = id
        self.tile_id = (id//4)
        self.suit = suit
        self.name = name
        if suit == "wind" or suit == "dragon":
            self.honor = True
        else:
            self.honor = False
            self.number = int(self.name)
    
    def is_honor(self):
        """Returns whether or not the tile is an honor tile"""
        return self.honor
    
    def get_id(self):
        return self.id
    
    def get_number(self):
        if not self.honor:
            return self.number
        else:
            raise Exception("You are trying to access the number of an honor tile")
    
    def get_suit(self):
        return self.suit
    
    def get_name(self):
        return self.name
    