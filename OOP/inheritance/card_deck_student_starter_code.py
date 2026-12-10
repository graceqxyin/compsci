import random



class Card:

    _value_dictionary = {'A': 1, 'J':11, 'Q':12, 'K':13}
    
    def __init__(self, value, suit):
        self._value = value
        self._suit = suit

    def value(self):

        if self._value in Card._value_dictionary:
            return Card._value_dictionary[self._value]
        else:
            return self._value

    def suit(self):
        return self._suit


    def __eq__(self, other_card):
        return self.value() == other_card.value() and self.suit() == other_card.suit()
    

    def __lt__(self, other_card):
        return self.value() < other_card.value()
            

    def __gt__(self, other_card):
        return self.value() > other_card.value()

    def __str__(self):
        return f'{self._value} of {self._suit}'

    def __repr__(self):
        return f'class Card(value={self._value}, suit={self._suit})'




class Deck:

    _num_cards = 52
    _card_values = ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K']
    _suits = ['hearts', 'spades', 'clubs', 'diamonds']
    #private variables, but not exactly connected to "self"

    def __init__(self):

        self._cards = self._generate_cards()

    def _generate_cards(self):
        #private parent function, used in parent __init__

        d = []
        for s in Deck._suits:
            for v in Deck._card_values:
                d.append(Card(v, s))
        return d

    def __getitem__(self, key):

        return self._cards[key]

    def __str__(self):
        s = ""
        for c in self._cards:
            s += c.__str__() + "\n"

        return s

    def shuffle(self):

        for i in range(0, 10):
            random.shuffle(self._cards)

    def __len__(self):
        return len(self._cards)

    def empty(self):
        return len(self._cards) == 0

    def deal(self):
        return self._cards.pop(0)




class BlackJack:

    def __init__(self):

        for i in range(8):
            current_deck = super().__init__()
            current_deck.shuffle()

        



class Canasta:
    def __init__(self):
        deck1 = Deck()
        deck2 = Deck()
        deck3 = Deck()

        card1 = Card(0, 'joker')
        card2 = Card(0, 'joker')
        card3 = Card(0, 'joker')
        card4 = Card(0, 'joker')
        card5 = Card(0, 'joker')
        card6 = Card(0, 'joker')

        deck_list = [deck1, deck2, deck3, card1, card2, card3, card4, card5, card6]



class Euchre:
    

    


        

        
