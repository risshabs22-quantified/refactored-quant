def run_backtest(prices, signals):
    """Simulate trading with $10,000 starting cash"""
    cash = 10000.0
    shares = 0.0
    portfolio_values = []
    
    for i in range(len(signals)):
        price = prices[i]
        signal = signals[i]
        
        # Check if signal changed today
        if i == 0:
            prev_signal = 0
        else:
            prev_signal = signals[i-1]
        
        # Buy signal (was cash, now buy)
        if signal == 1 and prev_signal == 0:
            shares = cash / price
            cash = 0.0
        
        # Sell signal (was stock, now cash)
        elif signal == 0 and prev_signal == 1:
            cash = shares * price
            shares = 0.0
        
        # Current portfolio value
        value = cash + shares * price
        portfolio_values.append(value)
    
    return portfolio_values
