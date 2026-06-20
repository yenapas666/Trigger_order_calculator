Here is the **README.md** file translated into English, maintaining the professional structure and formatting.

# 📈 Trigger Order Calculator

An interactive tool built with **Streamlit** to automatically calculate **Take Profit** prices and **Trigger Prices** based on a pivot price and a trading ratio.

## ✨ Features

*   **Take Profit Calculation**: Determines the target sell price and the number of tokens to sell to realize a profit based on a given percentage.
*   **Trigger Price Calculation**: Calculates the trigger buy price (often used for stop-loss or entry orders) and the estimated number of tokens to buy.
*   **Intuitive Interface**: Simplified input for token count, pivot price, and percentage ratio.
*   **Real-Time Results**: Instantly displays calculations upon request.

## 🚀 Installation

Ensure you have Python installed on your machine.

1.  **Clone the project or create a file** named `app.py` with the source code.
2.  **Install Dependencies**:
    Create a `requirements.txt` file containing:
    ```text
    streamlit
    ```
    Then run:
    ```bash
    pip install -r requirements.txt
    ```

## 💻 Usage

Launch the Streamlit application with the following command:

```bash
streamlit run trigger_order-calculator.py
```

Once running, open your browser to the address provided (usually `http://localhost:8501`).

### How to Use
1.  Enter the **number of tokens** you wish to trade.
2.  Set the **pivot price** (current price or entry price).
3.  Input the **trade ratio** as a percentage (e.g., 5 for 5%).
4.  Click **Calculate** to view the results:
    *   *Take profit price*: Target price to sell.
    *   *Number of tokens to sell*: Quantity to sell at that price.
    *   *Trigger price*: Trigger price to buy or protect.
    *   *Number of tokens to buy*: Estimated quantity at that level.

## 🧮 Calculation Logic

The application uses the following formulas:

*   **Take Profit**:
    $$ \text{Target Price} = \text{Pivot Price} + (\text{Pivot Price} \times \frac{\text{Ratio}}{100}) $$
*   **Trigger Price**:
    $$ \text{Trigger Price} = \text{Pivot Price} - (\text{Pivot Price} \times \frac{\text{Ratio}}{100}) $$

*Note: Token quantity calculations (`sell` and `buy`) are derived from the total trade value divided by the new unit price.*

## 📄 Project Structure

```text
.
├── app.py              # Main application source code
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## ⚠️ Disclaimer

This tool is provided for educational and informational purposes only. Financial calculations involve risks. Always verify results before executing real orders in financial markets.

## 🤝 Contributing

Contributions are welcome! Feel free to open an *issue* or submit a *pull request* to improve features or fix bugs.
