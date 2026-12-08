import pytest
from card_games.blackjack import BlackjackHand



def test_simple_hand_value():
    hand = BlackjackHand()
    hand.add_card((8, "Hearts"))
    hand.add_card((7, "Clubs"))

    assert hand.value() == 15


def test_ace_acounts_as_11():
    hand = BlackjackHand()
    hand.add_card(("Ace", "Spades"))
    hand.add_card((7, "Hearts"))

    assert hand.value() == 18


def test_ace_counts_as_1_when_needed():
    hand = BlackjackHand()
    hand.add_card(("Ace", "Spades"))
    hand.add_card((7, "Hearts"))
    hand.add_card((9, "Clubs"))

    assert hand.value() == 17  # Ace should count as 1 here


def test_multiple_aces():
    hand = BlackjackHand()
    hand.add_card(("Ace", "Spades"))
    hand.add_card(("Ace", "Clubs"))
    hand.add_card((9, "Hearts"))

    assert hand.value() == 21  # One Ace counts as 11, the other as 1


def test_natural_blackjack():
    hand = BlackjackHand()
    hand.add_card(("Ace", "Spades"))
    hand.add_card(("King", "Clubs"))

    assert hand.is_blackjack() is True


def test_bust():
    hand = BlackjackHand()
    hand.add_card(("King", "Spades"))
    hand.add_card(("Queen", "Clubs"))
    hand.add_card((5, "Hearts"))

    assert hand.is_bust() is True


def test_empty_hand_has_value_zero():
    hand = BlackjackHand()
    
    assert hand.value() == 0


def test_ace_10_counts_as_blackjack():
    hand = BlackjackHand()
    hand.add_card(("Ace", "Hearts"))
    hand.add_card((10, "Diamonds"))

    assert hand.is_blackjack() is True


def test_three_card_21_not_blackjack():
    hand = BlackjackHand()
    hand.add_card((7, "Hearts"))
    hand.add_card((7, "Diamonds"))
    hand.add_card((7, "Clubs"))

    assert hand.is_blackjack() is False
    assert hand.value() == 21


def test_reset_hand():
    hand = BlackjackHand()
    hand.add_card((5, "Hearts"))
    hand.add_card((6, "Diamonds"))

    hand.reset()

    assert hand.value() == 0
    assert len(hand.cards) == 0
