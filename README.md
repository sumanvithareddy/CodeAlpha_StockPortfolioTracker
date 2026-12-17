Stock Portfolio Tracker 📈

Project Overview

The Stock Portfolio Tracker is a simple Python application that calculates the total investment value of a user's stock holdings.

It allows users to enter stock names and quantities and calculates the individual and total investment values.

Features

- Displays available stocks and their prices.
- Accepts stock symbols from users.
- Takes the quantity of shares as input.
- Calculates individual investment values.
- Calculates total portfolio value.
- Handles invalid stock names and quantities.
- Saves portfolio details in a CSV file.

Available Stocks

Stock Symbol| Price
AAPL| $180
TSLA| $250
GOOGL| $150
MSFT| $420
AMZN| $190

Note: These are predefined sample prices, not live market prices.

Technologies Used

- Python 3
- CSV Module
- Dictionaries
- Lists
- While Loop
- If-Else Statements
- Exception Handling

How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder.
4. Run the following command:

python stock_portfolio_tracker.py

5. Enter the stock symbol.
6. Enter the quantity.
7. Type "done" to finish.
8. View your total investment.

Sample Output

===== STOCK PORTFOLIO TRACKER =====

Available Stocks:
AAPL: $180
TSLA: $250
GOOGL: $150
MSFT: $420
AMZN: $190

Enter stock name: AAPL
Enter quantity: 5
Stock added successfully!

Enter stock name: TSLA
Enter quantity: 8
Stock added successfully!

Enter stock name: done

Total Investment: $2900

Portfolio saved successfully!

Output File

The program generates a CSV file named "portfolio.csv" containing:

- Stock name
- Stock price
- Quantity
- Investment value
- Total investment

Project Objective

To understand Python dictionaries, lists, loops, conditional statements, user input, arithmetic operations, and CSV file handling through a practical project.

Author

Sumanvitha Reddy

Internship

CodeAlpha – Python Programming Internship

License

Created for educational and internship purposes.
