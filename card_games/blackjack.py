class BlackjackHand:
    
    def __init__(self):
        self.cards = []

    def add_card(self, card):
        self.cards.append(card)

    def value(self):
        total = 0
        aces = 0

        for rank, suit in self.cards:
            if rank == "Ace":
                total += 11
                aces += 1

            elif rank in ["Jack", "Queen", "King"]:
                total += 10

            else:
                total += rank

        # Downgrade Aces from 11 to 1 if total exceeds 21
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total


    def is_blackjack(self):
        return self.value() == 21 and len(self.cards) == 2


    def is_bust(self):
        return self.value() > 21


    def __str__(self):
        return ', '.join(f"{rank} of {suit}" for rank, suit in self.cards)

    def reset(self):
        self.cards.clear()

