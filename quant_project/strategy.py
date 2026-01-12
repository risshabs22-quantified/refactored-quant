def moving_average(prices, window):
    """Calculate moving average over 'window' days"""
    ma = []
    for i in range(len(prices)):
        if i < window - 1:
            ma.append(None)  # Not enough data yet
        else:
            # Average last 'window' prices
            avg = sum(prices[i-window+1:i+1]) / window
            ma.append(avg)
    return ma

def generate_signals(short_ma, long_ma):
    """1 = buy/hold stock, 0 = cash"""
    signals = []
    for i in range(len(short_ma)):
        if short_ma[i] is None or long_ma[i] is None:
            signals.append(0)
        elif short_ma[i] > long_ma[i]:
            signals.append(1)
        else:
            signals.append(0)
    return signals
