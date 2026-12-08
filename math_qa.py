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

    return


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


if __name__ == "__main__":
    app.run()
