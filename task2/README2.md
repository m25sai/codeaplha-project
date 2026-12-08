# Stock Portfolio Tracker

A simple console program that calculates the total value of a stock portfolio. The user enters stock names and quantities, and the program works out the investment value using a hardcoded price list.

## Features

- Uses a hardcoded dictionary of stock prices (no internet or API needed)
- Takes stock names and quantities as input
- Accepts lowercase or uppercase stock names
- Adds quantities together if the same stock is entered more than once
- Validates input: unknown stocks and invalid quantities are rejected
- Shows each holding's value and the total investment value
- Optionally saves the summary to a `.txt` file

## Requirements

- Python 3.6 or later
- No external libraries

## How to Run

1. Save the code as `stock_tracker.py`.
2. Open a terminal in the same folder.
3. Run:

   ```
   python stock_tracker.py
   ```

   On some systems you may need to use `python3` instead of `python`.

## How to Use

1. The program lists the available stocks and their prices.
2. Type a stock name (for example `AAPL`) and press Enter.
3. Type the number of shares you hold (a whole number greater than 0).
4. Repeat for as many stocks as you like.
5. Type `done` when you have finished entering stocks.
6. The program prints a summary and the total investment value.
7. Choose `yes` when asked if you want to save the result to `portfolio.txt`.

## Stock Prices

The prices are defined in the `stock_prices` dictionary at the top of the file:

| Stock | Price per share |
|-------|-----------------|
| AAPL  | $180            |
| TSLA  | $250            |
| GOOGL | $140            |
| MSFT  | $330            |
| AMZN  | $130            |

To add or change a stock, edit the dictionary, for example:

```python
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
}
```

## Example Session

```
Stock name: aapl
Quantity: 10
Added 10 share(s) of AAPL.

Stock name: tsla
Quantity: 5
Added 5 share(s) of TSLA.

Stock name: msft
Quantity: 2
Added 2 share(s) of MSFT.

Stock name: done

===== PORTFOLIO SUMMARY =====
AAPL: 10 x $180 = $1800
TSLA: 5 x $250 = $1250
MSFT: 2 x $330 = $660
Total investment value: $3710

Save result to a file? (yes/no): yes
Saved to portfolio.txt
```

## Output File

If you choose to save, the program creates `portfolio.txt` in the same folder with the summary shown above. Running the program again and saving will overwrite the previous file.

## Key Concepts Used

- Dictionaries
- Input and output
- Basic arithmetic
- File handling (optional)

## Project Structure

```
.
├── stock_tracker.py        # The program
├── portfolio.txt           # Created when you choose to save
└── README.md               # This file
```
