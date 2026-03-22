SUITS = ["Clubs", "Diamonds", "Hearts", "Spades"]

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        self.rank_index = RANKS.index(self.rank)
        self.suit_index = SUITS.index(self.suit)

    def __eq__(self, other):
        rank_equal = False
        suit_equal = False

        if self.rank_index == other.rank_index:
            rank_equal = True

        if self.suit_index == other.suit_index:
            suit_equal = True

        return rank_equal and suit_equal

    def __lt__(self, other):
        if self.rank_index < other.rank_index:
            return True
        
        if self.rank_index == other.rank_index and self.suit_index < other.suit_index:
            return True
        
        return False

    def __gt__(self, other):
        if self.rank_index > other.rank_index:
            return True
        
        if self.rank_index == other.rank_index and self.suit_index > other.suit_index:
            return True
        
        return False

    # don't touch below this line

    def __str__(self):
        return f"{self.rank} of {self.suit}"
