import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import numpy as np
    import polars as pl

    return np, pl


@app.cell
def _():
    # Game configuration

    stake = 1.00
    win_probability = 0.20
    win_payout = 5.00

    number_of_spins = 100_000

    print("Game configuration")
    print("------------------")
    print(f"Stake: €{stake:.2f}")
    print(f"Win probability: {win_probability:.0%}")
    print(f"Win payout: €{win_payout:.2f}")
    print(f"Number of spins: {number_of_spins:,}")
    return number_of_spins, stake, win_payout, win_probability


@app.cell
def _(np, number_of_spins, win_payout, win_probability):
    # Generate random numbers

    rng = np.random.default_rng(42)

    random_numbers = rng.random(number_of_spins)

    # Determine whether each spin wins
    wins = random_numbers < win_probability

    # Calculate payouts
    payouts = np.where(
        wins,
        win_payout,
        0.0,
    )

    print("First 20 random numbers:")
    print(random_numbers[:20])

    print("\nFirst 20 outcomes:")
    print(wins[:20])

    print("\nFirst 20 payouts:")
    print(payouts[:20])
    return payouts, wins


@app.cell
def _(np, number_of_spins, payouts, pl, stake, wins):
    # put the results into Polars
    df = pl.DataFrame({
        "spin": np.arange(1, number_of_spins + 1),
        "win": wins,
        "stake": np.full(number_of_spins, stake),
        "payout": payouts,
    })

    df.head()


@app.cell
def _(win_probability):
    from scipy.stats import binom

    trials = 100

    expected_wins = trials * win_probability
    variance = trials * win_probability * (1 - win_probability)
    standard_deviation = variance ** 0.5

    print(f"Expected wins: {expected_wins}")
    print(f"Variance: {variance}")
    print(f"Standard deviation: {standard_deviation}")

    probability_exactly_20 = binom.pmf(
        20,
        n=trials,
        p=win_probability,
    )

    print(f"Probability of exactly 20 wins: {probability_exactly_20:.2%}")

    probability_15_to_25 = (
        binom.cdf(25, n=trials, p=win_probability)
        - binom.cdf(15, n=trials, p=win_probability)
    )

    print(f"Probability of 15 to 25 wins: {probability_15_to_25:.2%}")


@app.cell
def _():
    import card_games.blackjack as blackjack

    my_hand = blackjack.BlackjackHand()

    my_hand.add_card(("Ace", "Spades"))
    my_hand.add_card((7, "Hearts"))
    my_hand.add_card((9, "Clubs"))

    print(my_hand)
    print("Value: ", my_hand.value())
    print("Blackjack: ", my_hand.is_blackjack())
    print("Bust: ", my_hand.is_bust())

    my_hand.reset()

    my_hand.add_card(("Ace", "Spades"))
    my_hand.add_card(("King", "Clubs"))

    print()
    print(my_hand)
    print("Value: ", my_hand.value())
    print("Blackjack: ", my_hand.is_blackjack())
    print("Bust: ", my_hand.is_bust())

    my_hand.reset()

    my_hand.add_card(("Ace", "Spades"))
    my_hand.add_card(("Ace", "Clubs"))
    my_hand.add_card((9, "Clubs"))

    print()
    print(my_hand)
    print("Value: ", my_hand.value())
    print("Blackjack: ", my_hand.is_blackjack())
    print("Bust: ", my_hand.is_bust())


    my_hand.reset()

    my_hand.add_card(("Ace", "Spades"))
    my_hand.add_card(("Ace", "Clubs"))
    my_hand.add_card((9, "Clubs"))
    my_hand.add_card((5, "Hearts"))

    print()
    print(my_hand)
    print("Value: ", my_hand.value())
    print("Blackjack: ", my_hand.is_blackjack())
    print("Bust: ", my_hand.is_bust())


    my_hand.reset()

    my_hand.add_card(("King", "Spades"))
    my_hand.add_card(("Queen", "Clubs"))
    my_hand.add_card((5, "Hearts"))

    print()
    print(my_hand)
    print("Value: ", my_hand.value())
    print("Blackjack: ", my_hand.is_blackjack())
    print("Bust: ", my_hand.is_bust())
    return (my_hand,)


@app.cell
def _(my_hand):
    import card_games.deck as deck

    # Natural Blackjack Probability Sim

    number_of_hands = 100_000

    my_deck = deck.CardDeck(seed=42)
    my_hand.reset()


    blackjack_count = 0

    for _ in range(number_of_hands):

        my_deck.reset()
        my_deck.shuffle()

        # my_hand = BlackjackHand()
    
        my_hand.add_card(my_deck.draw())
        my_hand.add_card(my_deck.draw())

        # print(my_hand)
        # print()
    
        if my_hand.is_blackjack():
            blackjack_count += 1
        my_hand.reset()

    simulated_probability = blackjack_count / number_of_hands

    # 4 x aces
    # 16 x 10 value cards ((10 J Q A) x 4 suits)
    # 52 cards in total

    # Possible orders:
    # ace first, ten value card second. (  4/52 * 16/51 ) = ( 1/13 * 16/51) = 16/663
    # ten value card first, ace second. ( 16/52 *  4/51 ) = ( 4/13 *  4/51) = 16/663
    # Total probability = 32/663 = ~4.83%


    theoretical_probability = 32 / 663

    print(f"Hands simulated: {number_of_hands:,}")
    print(f"Natural blackjacks: {blackjack_count:,}")

    print(f"Simulated probability: {simulated_probability:.4%}")
    print(f"Theoretical probability: {theoretical_probability:.4%}")

    print(f"Difference: {simulated_probability - theoretical_probability:.4%}")
    return blackjack_count, number_of_hands, theoretical_probability


@app.cell
def _(blackjack_count, number_of_hands, theoretical_probability):
    from scipy.stats import binomtest

    test_result = binomtest(
        k=blackjack_count,
        n=number_of_hands,
        p=theoretical_probability,
    )

    print(f"P-value: {test_result.pvalue:.4f}")


    confidence_interval = test_result.proportion_ci(
        confidence_level=0.95,
        method="exact",
    )

    print(
        f"95% confidence interval: "
        f"{confidence_interval.low:.4%} to "
        f"{confidence_interval.high:.4%}"
    )


@app.cell
def _():
    import polars as pl

    df = pl.DataFrame({
        "hand_id": list(range(1, 31)),

        "player_total": [
            20, 21, 25, 18, 22, 19, 21, 17, 26, 20,
            21, 23, 16, 19, 21, 24, 18, 20, 22, 21,
            15, 25, 19, 21, 18, 23, 20, 17, 21, 22
        ],

        "dealer_total": [
            18, 17, 19, 20, 16, 20, 19, 18, 22, 21,
            20, 19, 17, 18, 21, 20, 18, 20, 19, 18,
            21, 24, 19, 20, 17, 18, 22, 19, 21, 20
        ],

        "blackjack": [
            False, True, False, False, False, False, True, False, False, False,
            False, False, False, False, False, False, False, False, False, True,
            False, False, False, False, False, False, False, False, True, False
        ],

        "bust": [
            False, False, True, False, True, False, False, False, True, False,
            False, True, False, False, False, True, False, False, True, False,
            False, True, False, False, False, True, False, False, False, True
        ],

        "wager_eur": [
            1, 2, 5, 1, 10, 2, 5, 1, 20, 5,
            10, 2, 1, 5, 20, 10, 2, 1, 5, 10,
            1, 20, 2, 5, 10, 5, 1, 2, 20, 10
        ],

        "game_version": [
            "A", "A", "A", "A", "A", "A", "A", "A", "A", "A",
            "A", "A", "A", "A", "A",
            "B", "B", "B", "B", "B", "B", "B", "B", "B", "B",
            "B", "B", "B", "B", "B"
        ]
    })

    df
    return (pl,)


if __name__ == "__main__":
    app.run()
