from . import Tile
import math
import json
import copy
class Player:

    def __init__(self, p_id, seat_wind):
        self.p_id = p_id 
        self.points = 25000
        self.deck = []
        self.discarded = []
        self.locked = []
        self.seatWind = seat_wind

        self.tenpai = False
        self.menzechin = True

        #For yaku
        self.locked_riichi = False
        self.robbing_a_kan = False
        self.after_a_kan = False
        self.under_the_sea = False
        self.under_the_river = False
        self.ippatsu = False
        self.double_riichi = False
        self.mangan_at_draw = True
        self.blessing_of_heaven = True
        self.blessing_of_earth = True


    def set_deck(self, param_deck):
        self.deck = param_deck
    
    def add_to_deck(self, param_tile):
        self.deck = self.deck + param_tile

    def get_deck(self):
        return self.deck
    
    def print_deck(self, deck=[]):
        if len(deck)==0:
            deck = self.deck
        for i in range(len(deck)):
            print(f"{(i+1)}: {deck[i].suit} -> {str(deck[i].name)} ({deck[i].id}) ({deck[i].tile_id})")

    def get_locked(self):
        return self.locked
    
    def get_yaku_status_as_int_list(self):
        lookup_table = (0,8,9,10,11,12,15,30,31,32)
        bool_list = self.get_yaku_status_as_bool_list()
        status = []
        for i in range(len(bool_list)):
            if bool_list[i]:
                status.append(lookup_table[i])
        return status

    def get_yaku_status_as_bool_list(self):
        status = [
            self.locked_riichi,
            self.robbing_a_kan,
            self.after_a_kan,
            self.under_the_sea,
            self.under_the_river,
            self.ippatsu,
            self.double_riichi,
            self.mangan_at_draw,
            self.blessing_of_heaven,
            self.blessing_of_earth
        ]
        return status

    def player_turn(self):
        # return True if player wins False if not
        if True:
            self.player_input()
            return False
        elif 1:
            #kan whtaver
            return False
        else:
            # tsumo whatevs
            return True 
    
    def player_inbetween_turn(self, discarded):
        if True:
            pass

    def tenpai_check(self, tile_to_match:Tile, drawn:bool):
        """
        Tenpai check takes a tile to match and whether or not it's drawn or not,

        NOTE: I Will be using the term 'traditional' for regular tile matching
        Traditional matching does not include special hands such as seven pairs or
        thirteen orphans.
        """
        
        ron = self.tenpai and not drawn
        tsumo = self.tenpai and drawn
        
        chii= not drawn 
        pon = not drawn
        kan = True

        ordered_deck = self.get_ordered_deck(numbered=True, appendable_tile=tile_to_match, delete_empty=True)

       
        # dti = discarded tile index
        # cti = current tile index
        # on the first run the discarded tile is the first one so cti=1, 
        # on subsequent runs the discarded tile isn't the first so cti=0
        def initial_check()->tuple:
            """
            Figures out the first and second tiles in the ordered list\n
            fts, sts = first- and second-tile suit\n
            fti, sti = first- and second-tile index
            """
            fts = 0
            sts = 0
            fti = 0
            sti = 0
            for suit_i in range(len(ordered_deck)):
                if len(ordered_deck[suit_i]) >= 2:
                    fts = suit_i
                    sts = suit_i
                    sti = 1
                    return (fts,sts,fti,sti)
                elif len(ordered_deck[suit_i]) == 1:
                    sts, sti = self.calculate_next_cts_and_cti(ordered_deck, fts, fti, [(fts,fti)])
                    
                    return (fts,sts,fti,sti)

        fts,sts,fti,sti = initial_check()

        set_lists = []
        """
        {
        "discarded":(id),
        "discarded_name":(suit + " " + name),
        "tiles to finish":
        }
        """
        thirteen_orphans_list = []
        ct = (sts, sti)

        start_err_amount = self.pack_err_amount(0,0,0,0)

        for suit_i in range(len(ordered_deck)):
            for dti in range(len(ordered_deck[suit_i])):
                set_lists.append({
                    "discarded":ordered_deck[suit_i][dti].get_id(), 
                    "discarded_name":f"{ordered_deck[suit_i][dti].get_suit()} {ordered_deck[suit_i][dti].get_name()}" , 
                    "hand_list": self.tenpai_single_tile_recursive(ct, ordered_deck, start_err_amount, [(suit_i, dti)], 0)
                })
                
                thirteen_orphans_list.append({
                    "discarded":ordered_deck[suit_i][dti].get_id(), 
                    "discarded_name":f"{ordered_deck[suit_i][dti].get_suit()} {ordered_deck[suit_i][dti].get_name()}" , 
                    "hand_list": self.thirteen_orphans_tenpai_check(ordered_deck, (suit_i, dti))
                })
                ct = (fts, fti)
       
        #print(json.dumps(set_lists, indent=4))
        print(json.dumps(thirteen_orphans_list, indent=4))
    
        discards_to_hands_list = []
        for discarded in set_lists: 
            discard_info = {
                "discarded": discarded["discarded"],
                "discarded_name": discarded["discarded_name"],
                "hand_list": []
            }
            
            discard_info["hand_list"].append(
                self.transform_hand_list_recursive([],discarded["hand_list"], [[]], 0)
            )
            discards_to_hands_list.append(discard_info)

            
        print(json.dumps(discards_to_hands_list, indent=4))
        """
        What I need in the end:
        [
            { 
                "discarded": int,
                "discarded_name": str,
                "hand_list": [
                    {
                        "tiles_to_finish": [(str,str)],
                        "yaku": [
                            --I need to figure out how to store the yaku in this list, 
                            but I need to learn the point calculation anyway
                        ],
                        "dora": int, --I might just instead calculate this at the end of the round instead
                        "ura-dora": int, --I might just instead calculate this at the end of the round instead
                    }
                ]
                
            }
        ]
        """
        # Next up I think I need discards_to_hands_list to get a new field for the valid tiles to finish the deck 
        # But this needs to return something already it's gone too far.
        # Although Idk, maybe I should just call the yaku/han/point calculation in this function
        # That way you only would need to call tenpai_check and it would return the tile to discard, 
        # the yaku/han/points that matches it etc.
        # sounds cool idk 
        # Yaku/han/point calculation would need the actual tiles itself so I could probably 
        # verify it easily using the discards_to_hands_list. 
        


    def tenpai_single_tile_recursive(self, ct:tuple, ordered_deck:list, err_amount:list, forbidden_tiles:list, depth:int)->list:
        """
        ct = current tile (suit, index)\n
        ordered_deck = return value of get_ordered_deck()\n
        pair_amount = amount of pairs assigned thus far\n
        unf_amount = amount of unfinished series' thus far\n
        sunf_amount = amount of unfinished single tiles\n\n

        Acceptable error amounts:\n 
        2x Pair \n
        1x Pair + 1x Unf \n 
        1x Sunf

        I do traditional matching and seven pairs matching through this function, 
        thirteen orphans is done later to avoid further convolution.
        """
     
        set_list = []

        self.sunf_check(ct, ordered_deck, err_amount, forbidden_tiles, depth, set_list)
        set_list = self.tenpai_layer1_check(ct, ordered_deck, err_amount, forbidden_tiles, depth, set_list)


        returnable_set_list = []

        
        for set in set_list:
            if type(set[1]) == str:
                if depth == 4:
                    # Essentially if it returns "valid" and we have 5 sets created then it may be returned
                    returnable_set_list.append(set)

                elif set[2]["seven_pairs"]:
                    returnable_set_list.append(set)

            elif len(set[1]) != 0:
                returnable_set_list.append(set)

        return returnable_set_list

    def sunf_check(self, ct:tuple, ordered_deck:list, err_amount:list, forbidden_tiles:list, depth:int, set_list:list):
        
        cts, cti = ct
        pair_amount, unf_amount, sunf_amount, finished_amount = self.unpack_err_amount(err_amount)
        
        next_forbidden_tiles = forbidden_tiles+[(cts,cti)]
        
        regular_err_check = self.err_amount_check(pair_amount+1, unf_amount, sunf_amount, finished_amount)
        seven_pairs_err_check = self.err_amount_check(pair_amount+1, unf_amount, sunf_amount, finished_amount, seven_pairs=True)

        if regular_err_check or seven_pairs_err_check:
            if self.no_tiles_left(ordered_deck,next_forbidden_tiles):
                set_data = self.pack_set_data(
                    pair_amount,unf_amount,sunf_amount+1, finished_amount,
                    seven_pairs=seven_pairs_err_check,
                    thirteen_orphans=False
                )
                set_list.append([
                    [ordered_deck[cts][cti].get_id()], 
                    "valid",
                    set_data
                ])

            else:
                next_err_amount = self.pack_err_amount(pair_amount, unf_amount, sunf_amount+1, finished_amount)
                next_ct = self.calculate_next_cts_and_cti(ordered_deck, cts, cti, next_forbidden_tiles)
                
                set_list.append([
                    [ordered_deck[cts][cti].get_id()], 
                    self.tenpai_single_tile_recursive(next_ct, ordered_deck, next_err_amount, next_forbidden_tiles, depth+1)
                ])

        return set_list

    def tenpai_layer1_check(self, ct:tuple, ordered_deck:list, err_amount:list, forbidden_tiles:list, depth:int, set_list:list):
        
        cts, cti = ct
        pair_amount, unf_amount, sunf_amount, finished_amount = self.unpack_err_amount(err_amount)

        for i in range(cti+1, len(ordered_deck[cts])):
            if self.is_forbidden((cts,i), forbidden_tiles): 
                continue

            l1_match = self.match_two_tiles(ordered_deck[cts][cti], ordered_deck[cts][i])
            if l1_match[0]:
                id_list = [ordered_deck[cts][cti].get_id(), ordered_deck[cts][i].get_id()]
                #Tiles match
                if l1_match[1]  == "series":
                    if self.err_amount_check(pair_amount, unf_amount+1, sunf_amount, finished_amount):
                        next_forbidden_tiles = forbidden_tiles+[(cts,cti), (cts,i)]

                        if self.no_tiles_left(ordered_deck, next_forbidden_tiles):
                            set_data = self.pack_set_data(pair_amount,unf_amount+1,sunf_amount, finished_amount)
                            set_list.append([
                                id_list, 
                                "valid", 
                                set_data
                            ])
                            continue

                        next_err_amount = self.pack_err_amount(pair_amount, unf_amount+1, sunf_amount, finished_amount)
                        next_ct = self.calculate_next_cts_and_cti(ordered_deck, cts, cti, next_forbidden_tiles)

                        set_list.append([
                            id_list, 
                            self.tenpai_single_tile_recursive(next_ct, ordered_deck, next_err_amount, next_forbidden_tiles, depth+1)
                        ])

                else:
                    next_forbidden_tiles = forbidden_tiles+[(cts,cti), (cts,i)]

                    regular_err_check = self.err_amount_check(pair_amount+1, unf_amount, sunf_amount, finished_amount)
                    seven_pairs_err_check = self.err_amount_check(pair_amount+1, unf_amount, sunf_amount, finished_amount, seven_pairs=True)

                    if regular_err_check or seven_pairs_err_check:
                    
                        if self.no_tiles_left(ordered_deck, forbidden_tiles+[(cts,cti), (cts,i)]):

                            set_data = self.pack_set_data(
                                pair_amount+1,unf_amount,sunf_amount, finished_amount, 
                                seven_pairs=seven_pairs_err_check, 
                                thirteen_orphans=False
                            )
                            set_list.append([
                                id_list,
                                "valid", 
                                set_data
                            ])
                            continue
                        
                        next_err_amount = self.pack_err_amount(pair_amount+1, unf_amount, sunf_amount, finished_amount)
                        next_ct = self.calculate_next_cts_and_cti(ordered_deck, cts, cti, next_forbidden_tiles)

                        set_list.append([
                            id_list, 
                            self.tenpai_single_tile_recursive(next_ct, ordered_deck, next_err_amount, next_forbidden_tiles, depth+1)
                        ])

                set_list = self.tenpai_layer2_check(ct, ordered_deck, err_amount, forbidden_tiles, depth, set_list, i)

        return set_list
    
    def tenpai_layer2_check(self, ct:tuple, ordered_deck:list, err_amount:list, forbidden_tiles:list, depth:int, set_list:list, i:int):

        cts, cti = ct
        pair_amount, unf_amount, sunf_amount, finished_amount = self.unpack_err_amount(err_amount)

        for j in range(i+1, len(ordered_deck[cts])):
            if self.is_forbidden((cts,j), forbidden_tiles):
                continue
            
            l2_match = self.match_two_with_one([ordered_deck[cts][cti], ordered_deck[cts][i]], ordered_deck[cts][j])
            if l2_match[0]:
                if not self.err_amount_check(pair_amount, unf_amount, sunf_amount, finished_amount+1):
                    continue
                id_list = [ordered_deck[cts][cti].get_id(), ordered_deck[cts][i].get_id(), ordered_deck[cts][j].get_id()]
                next_forbidden_tiles = forbidden_tiles+[(cts,cti), (cts,i), (cts,j)]

                if self.no_tiles_left(ordered_deck,next_forbidden_tiles):
                    set_data = self.pack_set_data(pair_amount,unf_amount,sunf_amount, finished_amount+1)
                    set_list.append([
                        id_list,
                        "valid", 
                        set_data
                    ])
                    continue

                next_err_amount = self.pack_err_amount(pair_amount, unf_amount, sunf_amount, finished_amount+1)
                next_ct = self.calculate_next_cts_and_cti(ordered_deck, cts, cti, next_forbidden_tiles)

                set_list.append([
                    id_list,
                    self.tenpai_single_tile_recursive(next_ct, ordered_deck, next_err_amount, next_forbidden_tiles, depth+1)
                ])

                
                if l2_match[1] == "triplet":
                    self.tenpai_layer3_check(ct, ordered_deck, err_amount, forbidden_tiles, depth, set_list, i, j)

        return set_list

    def tenpai_layer3_check(self, ct:tuple,  ordered_deck:list, err_amount:list, forbidden_tiles:list, depth:int, set_list:list, i:int, j:int):

        cts, cti = ct
        pair_amount, unf_amount, sunf_amount, finished_amount = self.unpack_err_amount(err_amount)

        for k in range(j+1, len(ordered_deck[cts])):
            if self.is_forbidden((cts,k), forbidden_tiles):
                continue

            l3_match = self.match_three_with_one([ordered_deck[cts][cti], ordered_deck[cts][i], ordered_deck[cts][j]], ordered_deck[cts][k])
            if l3_match[0]:
                if not self.err_amount_check(pair_amount, unf_amount, sunf_amount, finished_amount+1):
                    continue

                next_forbidden_tiles = forbidden_tiles+[(cts,cti), (cts,i), (cts,j), (cts,k)]
                id_list = [ordered_deck[cts][cti].get_id(), ordered_deck[cts][i].get_id(), ordered_deck[cts][j].get_id(), ordered_deck[cts][k].get_id()]

                if self.no_tiles_left(ordered_deck, next_forbidden_tiles):
                    set_data = self.pack_set_data(pair_amount,unf_amount,sunf_amount, finished_amount+1)
                    
                    set_list.append([id_list, "valid", set_data])
                    
                    continue
                
                next_err_amount = self.pack_err_amount(pair_amount, unf_amount, sunf_amount, finished_amount+1)
                next_ct = self.calculate_next_cts_and_cti(ordered_deck, cts, cti, next_forbidden_tiles)

                set_list.append([
                    id_list, 
                    self.tenpai_single_tile_recursive(next_ct, ordered_deck, next_err_amount, next_forbidden_tiles, depth+1)
                ])

        return set_list
      
    def thirteen_orphans_tenpai_check(self, ordered_deck:list, discarded_tile:tuple)->list:
        
        discard = ordered_deck[discarded_tile[0]][discarded_tile[1]]
        no_pair = True
        valid_tiles = []
        checked_tiles = []
        unchecked_tiles = []
        thirteen_orphans_tiles = (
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
        for tile in thirteen_orphans_tiles:
            unchecked_tiles.append((tile[1],tile[2]))
            valid_tiles.append(Tile.Tile(tile[0], tile[1], tile[2]))
        valid_ordered = self.get_ordered_deck(deck=valid_tiles)

        for suit in ordered_deck:
            for tile in suit:
                if tile == discard:
                    continue
                if self.match_tile_to_list(tile, valid_ordered[tile.get_suit()]):
                    tile_as_tuple = (tile.get_suit(), tile.get_name())
                    if tile_as_tuple in checked_tiles:
                        if no_pair:
                            paired_tile = tile_as_tuple
                            no_pair = False
                        else:
                            print("kys")
                            return None
                    else:
                        checked_tiles.append(tile_as_tuple)
                else:
                    return None
        
        if not no_pair:
            
            for tile in checked_tiles:
                unchecked_tiles.remove(tile)
                
        set_info = {
            "yaku": [],
            "tiles_to_finish":unchecked_tiles
        }
        if no_pair:
            set_info["yaku"].append(43)
        else:
            set_info["yaku"].append(38)
        return set_info
        

    def unpack_err_amount(self, err_amount):
        pair_amount = err_amount["pair_amount"]
        unf_amount = err_amount["unf_amount"]
        sunf_amount = err_amount["sunf_amount"]
        finished_amount = err_amount["finished_amount"]
        return (pair_amount, unf_amount, sunf_amount, finished_amount)
        
    def pack_err_amount(self, pair_amount:int, unf_amount:int, sunf_amount:int, finished_amount:int):
        return {
            "pair_amount": pair_amount,
            "unf_amount": unf_amount,
            "sunf_amount": sunf_amount,
            "finished_amount": finished_amount
        }
    
    def pack_set_data(self, pair_amount:int, unf_amount:int, sunf_amount:int, finished_amount:int, seven_pairs:bool=False, thirteen_orphans:bool=False):
        """ 
        For now this function and pack_err_amount are the same, however once yaku counting is implemented that will change
        """
        return {
            "pair_amount": pair_amount,
            "unf_amount": unf_amount,
            "sunf_amount": sunf_amount,
            "finished_amount": finished_amount,
            "seven_pairs": seven_pairs,
            "thirteen_orphans": thirteen_orphans
        }

    def no_tiles_left(self, ordered_deck:list, forbidden_tiles:list)->bool:
        """
        Compare ordered_deck and forbidden_tiles and if all tiles in ordered_deck are forbidden, return True. Otherwise, return False.
        """
        for suit_i in range(len(ordered_deck)):
            for index in range(len(ordered_deck[suit_i])):
                if (suit_i, index) not in forbidden_tiles:
                    return False
        return True

    def is_last_tile(self, ordered_deck:list, ct:tuple, dt:tuple=(0,0))->bool:
        """
        Given a tile and an optional deleted tile returns a boolean representing
        whether or not the tile is the last one in the deck. (excluding the deleted tile as well)\n
        Sorta legacy thing, I'll keep it here just in case
        """
        cts, cti = ct
        dts, dti = dt

        reduction = 0
        if dti >= len(ordered_deck[dts])-1:
            if dts >= len(ordered_deck)-1:
                reduction = 1

        if cti >= len(ordered_deck[cts])-1-reduction:
            if cts >= len(ordered_deck)-1:
                return True
        return False

    def err_amount_check(self, pair_amount:int, unf_amount:int, sunf_amount:int, finished_amount:int, seven_pairs:bool=False, thirteen_orphans:bool=False)->bool:
        """
        Returns whether or not error amounts given are acceptable for tenpai\n
        Acceptable error amounts:\n 
        2x Pair \n
        1x Pair + 1x Unf \n 
        1x Sunf\n
        You can set seven_pairs or thirteen_orphans to true to do error checking for special hands\n
        Seven pairs acceptable error amounts:\n
        1x Sunf, all other pairs\n
        Thirteen orphans acceptable error amounts:\n
        1x Pair, all other sunf (actual terminal/honor tile matching must be done seperately)
        """
        if seven_pairs:
            math_fun = sunf_amount*1 + unf_amount*2 + finished_amount*2
            return (math_fun < 2)

        math_fun = sunf_amount*6 + pair_amount*3 + 3**unf_amount
        return (math_fun <= 7)

    def calculate_next_cts_and_cti(self, ordered_deck:list, cts:int, cti:int, forbidden_tiles:list):
        for suit_i in range(cts, len(ordered_deck)):
            for index in range(len(ordered_deck[suit_i])):
                if not self.is_forbidden((suit_i, index), forbidden_tiles):
                    return (suit_i, index)
        
        raise Exception("""Tried to get next tile while there are no unforbidden tiles left.\n
            Please make sure no_tiles_left() has been implemented correctly"""
        )

    def is_forbidden(self, tile:tuple, forbidden_tiles:list):
        if tile in forbidden_tiles:
            return True
        return False
        
    def transform_hand_list_recursive(self, hand_list_thus_far, part_of_hand_list_to_add, entire_hand_list, appending_index):
        """Transforms the set_list from the tree version gotten through recursion to an easier to navigate list"""
        
        for branch_i in range(len(part_of_hand_list_to_add)):
            if branch_i >= 1:
                entire_hand_list.append([])

            next_hand_list = copy.deepcopy(hand_list_thus_far)
            next_hand_list.append(tuple(
                part_of_hand_list_to_add[branch_i][0]
            ))

            
            if type(part_of_hand_list_to_add[branch_i][1]) == str:
                stats = part_of_hand_list_to_add[branch_i][2]

                # branch_i should never be anything but zero here, adding it just in case
                # Here in the if statement this is the only place where we write anything concrete into entire_hand_list,
                # in the else statement it simply tries to get the return value from a layer down the tree.
                entire_hand_list[appending_index+branch_i] = {
                    "set_list": next_hand_list,
                    "pair_amount": stats["pair_amount"],
                    "unf_amount": stats["unf_amount"],
                    "sunf_amount": stats["sunf_amount"],
                    "finished_amount": stats["finished_amount"],
                    "seven_pairs": stats["seven_pairs"],
                    "thirteen_orphans": stats["thirteen_orphans"]
                }
                
            else:
                entire_hand_list = self.transform_hand_list_recursive(
                    next_hand_list, part_of_hand_list_to_add[branch_i][1], entire_hand_list, appending_index+branch_i
                )
                

        return entire_hand_list

    def chii_pon_kan_check(self, discarded_tile):
        ordered_deck = self.get_ordered_deck()
        subdeck = ordered_deck[discarded_tile.suit]

        cpk_list = self.cpk_layer_1_match(subdeck,discarded_tile)
        
        return cpk_list
    
    
    def cpk_layer_1_match(self, subdeck, tile):
        """
        Given a subdeck (generally tiles of specific suit in a deck) 
        go through all possible matches within that subdeck and see if 
        the given tile matches
        """
        c_list = []
        p_list = []
        k_list = []
        cpk_list = (c_list, p_list, k_list)

        for i in range(len(subdeck)-1):
            l1_match = self.match_two_tiles(subdeck[i], tile)
            if not l1_match[0]:
                continue
            cpk_list = self.cpk_layer_2_match(subdeck, [subdeck[i], tile], i, cpk_list)

        return cpk_list

    def cpk_layer_2_match(self, subdeck, l1_list, i, cpk_list):
        c_list, p_list, k_list = cpk_list
        for j in range(i+1, len(subdeck)):
            l2_match = self.match_two_with_one(l1_list,subdeck[j])
            if not l2_match[0]:
                continue
            if l2_match[1] == "triplet":
                p_list.append((l1_list[0],l1_list[1],subdeck[j]))
            else:
                c_list.append(((l1_list[0],l1_list[1],subdeck[j])))

            cpk_list = (c_list, p_list, k_list)

            if j>=len(subdeck)-1:
                continue

            cpk_list = self.cpk_layer_3_match(subdeck, [l1_list[0],l1_list[1],subdeck[j]], j, cpk_list)
        
        return cpk_list
    
    def cpk_layer_3_match(self, subdeck, l2_list, j, cpk_list):
        """
        Essentially kan match 3 to 1 match 
        """
        c_list, p_list, k_list = cpk_list

        for k in range(j+1, len(subdeck)):
            l3_match = self.match_three_with_one(l2_list, subdeck[k])
            if not l3_match[0]:
                continue
            k_list.append((l2_list[0],l2_list[1],l2_list[2],subdeck[k]))
        
        cpk_list = (c_list, p_list, k_list)

        return cpk_list


    def match_three_with_one(self,unfinished_set,tile) -> tuple[bool, str]:
        if(self.tiles_are_same(unfinished_set+[tile])):
            return (True,"quadruplet")
        
        return (False, "quadruplet")
        

    def match_two_with_one(self,unfinished_set,tile) -> tuple[bool, str]:
        """
        Given unfinished_set should contain two tiles and pass through the
        match_two_tiles() method
        """
        if(self.tiles_are_same(unfinished_set+[tile])):
            return (True,"triplet")
        elif(unfinished_set[0].is_honor() or unfinished_set[1].is_honor() or tile.is_honor()):
            return (False, "triplet")
        elif(unfinished_set[0].get_suit() != unfinished_set[1].get_suit() or unfinished_set[0].get_suit() != tile.get_suit()):
            return (False, "series")
        
        sorted_tiles = sorted(unfinished_set+[tile], key=lambda x: x.number, reverse=True)
        return ( (sorted_tiles[0].number - sorted_tiles[1].number == 1) and (sorted_tiles[0].number - sorted_tiles[2].number == 2), "series" )


    def match_two_tiles(self, tile1: Tile, tile2: Tile) -> tuple[bool, str]:
        """
        Takes two tiles and returns a tuple
        tuple bool is True if tiles match
        tuple str is whether or not it matches as a series or pair
        if tuple bool is False you can ignore str
        """
        if self.tiles_are_same([tile1,tile2]):
            return (True, "pair")
        
        if tile1.is_honor() or tile2.is_honor():
            return (False, "pair")
        
        if tile1.get_suit() == tile2.get_suit():
            return (math.isclose(tile1.get_number(), tile2.get_number(), abs_tol=2), "series")
        
        return (False, "pair")
                
    def tiles_are_same(self,tiles):
        """
        All tiles in list are the same tile
        """
        
        for i in range(1, len(tiles)):
            if(tiles[0].get_suit() == tiles[i].get_suit() and tiles[0].get_name() == tiles[i].get_name()):
                continue
            else:
                return False
        return True

    def match_tile_to_list(self, tile: Tile, list_of_tiles:list) -> bool:
        """
        Returns true if given tile is the same as any of the tiles in list_of_tiles
        """
        for tile_in_list in list_of_tiles:
            if self.tiles_are_same([tile_in_list, tile]):
                return True
        
        return False

    def tiles_have_same_id(self, tiles):
        for i in range(1, len(tiles)):
            if(tiles[0].get_id() == tiles[i].get_id()):
                continue
            else:
                return False
        return True

    def player_input(self):
        print(f"Player {self.p_id} out of these tiles which one do you want to discard?")
        self.print_deck()
        discarding = int(input(""))

        self.discarded.append(
            self.deck[discarding-1]
        )
        del self.deck[discarding-1]
        self.print_deck()

    def get_ordered_deck(self, deck=None, numbered=False, appendable_tile=None, delete_empty=False):
        """
        Returns a deck seperated into key value pairs, where the key is the suit and value is a list of tiles in that suit
        set numbered to true if you want the keys to just be numbers\n
        deck: Manually set the deck, by default takes self.deck\n
        appendable_tile: Give a tile to append to the ordered deck, for example a drawn tile\n
        delete_empty: Remove the empty suits out of the ordered deck
        """
        ordered_deck = {
            "bamboo": [],
            "a_bead": [],
            "letter": [],
            "wind": [],
            "dragon": []
        }
        if deck == None:
            deck = self.deck

        for tile in deck:
            ordered_deck[tile.get_suit()].append(tile)

        if appendable_tile:
            ordered_deck[appendable_tile.get_suit()].append(appendable_tile)

        if delete_empty:
            new_deck = {}
            for suit, subdeck in ordered_deck.items():
                if len(subdeck) != 0:
                    new_deck[suit] = subdeck
            ordered_deck = new_deck

        if numbered:
            return list(ordered_deck.values())
            
        return ordered_deck 