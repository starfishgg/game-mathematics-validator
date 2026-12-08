import pytest
from card_games.deck import CardDeck



def test_new_deck_has_52_cards():
    deck = CardDeck()
    
    assert deck.remaining() == 52


def test_deck_contains_52_unique_cards():
    deck = CardDeck()
    unique_cards = set(deck.cards)
    
    assert len(unique_cards) == 52


def test_drawing_card_reduces_deck():
    deck = CardDeck()
    
    card = deck.draw()
    
    assert len(card) == 2  # Each card is a tuple of (rank, suit)
    assert deck.remaining() == 51


def test_drawing_all_cards_leaves_empty_deck():
    deck = CardDeck()
    
    drawn_cards = []
    for _ in range(52):
        drawn_cards.append(deck.draw())
    
    assert deck.remaining() == 0
    assert len(set(drawn_cards)) == 52


def test_drawing_from_empty_deck_raises_error():
    deck = CardDeck()
    
    # Draw all cards
    for _ in range(52):
        deck.draw()
    
    with pytest.raises(ValueError):
        deck.draw()


def test_shuffle_does_not_change_cards():
    deck = CardDeck()
    original_cards = set(deck.cards)
    
    deck.shuffle()
    
    assert set(deck.cards) == set(original_cards)  # Same cards, just shuffled


def test_reset_restores_full_deck():
    deck = CardDeck()
    
    # Draw some cards
    for _ in range(10):
        deck.draw()
    
    assert deck.remaining() == 42
    
    deck.reset()
    
    assert deck.remaining() == 52