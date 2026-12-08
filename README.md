# Game Mathematics Validator

A Python-based project exploring mathematical validation and statistical
testing of casino-style games.

The project focuses on simulating game outcomes, comparing observed results
against theoretical probabilities, and applying statistical methods to
investigate whether a game behaves as expected.

## Objectives

- Build reusable Python classes for card games.
- Simulate game outcomes using reproducible random number generation.
- Calculate theoretical probabilities and expected values.
- Analyse simulation results using Polars.
- Apply statistical hypothesis testing using SciPy.
- Develop automated tests using pytest.
- Explore game performance metrics such as Return to Player (RTP).

## Technologies

- Python
- NumPy
- Polars
- SciPy
- Marimo
- pytest
- Matplotlib

## Current Features

- Card deck implementation with shuffling and drawing.
- Blackjack hand evaluation.
- Ace valuation and natural Blackjack detection.
- Automated unit tests for deck and hand behaviour.
- Simulation of natural Blackjack probabilities.

## Installation

Clone the repository:

    git clone YOUR_REPOSITORY_URL
    cd math-qa

Install dependencies:

    python -m pip install -r requirements.txt

## Running Tests

    python -m pytest -v

## Running Marimo

    marimo edit cards.py

## Planned Development

- Importing data from csv.
- DataFrame manipulation.
- Statistical validation of simulated game outcomes.
- Polars-based analysis of game results.
- Hypothesis testing using SciPy.
- RTP and expected-value validation.
- Comparison of different game configurations.
- Visualisation of simulation results.

## Disclaimer

This is an independent educational and portfolio project.
It is not affiliated with or endorsed by any gambling company.
