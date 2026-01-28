#CONSTANTS
global winds, suits, num_suits, dragons 
suits = ("bamboo", "a_bead", "letter", "wind", "dragon")
num_suits = ("bamboo", "a_bead", "letter")
winds = ("east", "south", "west", "north")
dragons = ("W_D", "G_D", "R_D")
bamboo_tiles = tuple(range(0,35))
a_bead_tiles = tuple(range(36,71))
letter_tiles = tuple(range(72,107))
terminal_tiles = (0,1,2,3,32,33,34,35,36,37,38,39,68,69,70,71,72,73,74,75,104,105,106,107)
honor_tiles = tuple(range(108,135))
yaku_name_list = (
    "Riichi", "All Simples", "Fully Concealed Hand", "Seat Wind", "Prevalent Wind",
    "Dragons", "Pinfu", "Pure Double Sequence", "Robbing a Kan", "After a Kan",
    "Under the Sea", "Under the River", "Ippatsu", "Dora", "Red Five",
    
    "Double Riichi", "Triple Triplets", "Three Quads", "All triplets",
    "Three Concealed Triplets", "Little Three Dragons", 
    "All Terminals and Honors", "Seven Pairs", "Half Outside Hand", 
    "Pure Straight", "Mixed Triple Sequence", 
    
    "Twice Pure Double Sequence", "Fully Outside Hand", "Half Flush", 
    
    "Full Flush", 
    
    "Mangan at Draw",
    
    "Blessing of Heaven", "Blessing of Earth", "Big Three Dragons", 
    "Four Concealed Triplets", "All Honors", "All Green", "All Terminals",
    "Thirteen Orphans", "Four Little Winds", "Four Quads", "Nine Gates",

    "Single-wait Four Concealed Triplets", "Thirteen-wait Thirteen Orphans",
    "True Nine Gates", "Four Big Winds",
)

for i in range(len(yaku_name_list)):
    print(str(i)+": ", yaku_name_list[i])
