# Simple Python Slot Machine Game

A command-line based Slot Machine simulator built using Python. The game features weighted probabilities for different symbols, dynamic balance tracking, a simulated tax system on jackpots, and a persistent session state.

## Features

- **Weighted Symbol Probability:** Symbols don't appear with equal chances; rarer symbols yield higher payouts.
- **Dynamic Payouts:** Win rewards for matching 2 symbols, or hit the Jackpot by matching all 3.
- **Tax Mechanics:** The house automatically deducts a 10% tax on any Jackpot win.
- **Session Menu:** Easily check your current balance, read the game rules, or jump right into the action.

## Game Rules

- **Starting Balance:** $100
- **Cost per Spin:** $2
- **Match 2 Symbols:** Wins $4
- **Match 3 Symbols (Jackpot):** Payout depends on the symbol:
  - 🍄 Mushroom: $25
  - 🍎 Apple: $15
  - 🍇 Grapes: $12
  - 🍋 Lemon: $10
  - 🥒 Cucumber: $8

## Probability & Weights

The game utilizes Python's `random.choices()` with specified weights to determine the outcome of each spin:

| Symbol | Weight (Probability) | Payout |
| :---: | :---: | :---: |
| 🍋 | Highest Chance (30) | $10 |
| 🍇 | Medium-High (25) | $12 |
| 🍎 | Medium (20) | $15 |
| 🥒 | Low-Medium (15) | $8 |
| 🍄 | Lowest Chance (10) | $25 |

## How to Run

### Prerequisites
Make sure you have Python installed.

### Steps
1. Save the code in a file named `main.py`.
2. Open your terminal or command prompt.
3. Run the script:
   ```bash
   python main.py
