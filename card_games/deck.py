import random

class CardDeck:

    def __init__(self, seed: int=42):
        self.rng = random.Random(seed)
        self.reset()


    def shuffle(self):
        self.rng.shuffle(self.cards)


    def draw(self):
        if not self.cards:
            raise ValueError("No more cards in the deck.")
        return self.cards.pop()


    def remaining(self):
        return len(self.cards)


    def reset(self):
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        ranks = list(range(2,11)) + ["Jack", "Queen", "King", "Ace"]

        self.cards = [
            (rank, suit)
            for suit in suits
            for rank in ranks
        ]


