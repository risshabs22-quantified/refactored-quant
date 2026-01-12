def calculate_metrics(portfolio_values, prices):
    """Calculate performance stats"""
    initial_cash = 10000.0
    
    # Strategy metrics
    total_return = ((portfolio_values[-1] / initial_cash) - 1) * 100
    
    # Buy and hold: buy day 1, hold to end
    shares_buy_hold = initial_cash / prices[0]
    buy_hold_final = shares_buy_hold * prices[-1]
    buy_hold_return = ((buy_hold_final / initial_cash) - 1) * 100
    
    return {
        'strategy_return': total_return,
        'buy_hold_return': buy_hold_return,
        'final_value': portfolio_values[-1]
    }
