from data_loader import load_prices

# Load data
dates, closes = load_prices('prices.csv')

# Test: print first 5 days
print("First 5 days:")
for i in range(5):
    print(f"Date: {dates[i]}, Close: {closes[i]}")

print(f"\nTotal days: {len(dates)}")

from data_loader import load_prices
from strategy import moving_average, generate_signals

dates, closes = load_prices('prices.csv')

# Calculate MAs (20-day short, 50-day long)
short_ma = moving_average(closes, 20)
long_ma = moving_average(closes, 50)

# Generate signals
signals = generate_signals(short_ma, long_ma)

print(f"✅ Loaded {len(dates)} days")
print(f"First 5 signals: {signals[:5]}")
print("✅ Moving averages working!")

from data_loader import load_prices
from strategy import moving_average, generate_signals
from backtest import run_backtest

dates, closes = load_prices('prices.csv')
short_ma = moving_average(closes, 20)
long_ma = moving_average(closes, 50)
signals = generate_signals(short_ma, long_ma)

# Run backtest
portfolio_values = run_backtest(closes, signals)

print(f"✅ Backtest complete!")
print(f"Starting cash: $10,000")
print(f"Ending value: ${portfolio_values[-1]:.2f}")
print(f"Total return: {((portfolio_values[-1]/10000)-1)*100:.1f}%")


from data_loader import load_prices
from strategy import moving_average, generate_signals
from backtest import run_backtest
from report import calculate_metrics

# Load and process
dates, closes = load_prices('prices.csv')
short_ma = moving_average(closes, 20)
long_ma = moving_average(closes, 50)
signals = generate_signals(short_ma, long_ma)
portfolio_values = run_backtest(closes, signals)

# Results
metrics = calculate_metrics(portfolio_values, closes)

print("🎯 MOVING AVERAGE STRATEGY RESULTS")
print("=" * 40)
print(f"Strategy Final Value:  ${metrics['final_value']:,.2f}")
print(f"Strategy Return:      {metrics['strategy_return']:+.1f}%")
print(f"Buy & Hold Return:    {metrics['buy_hold_return']:+.1f}%")
print(f"Strategy Beat Market: {'✅ YES' if metrics['strategy_return'] > metrics['buy_hold_return'] else '❌ NO'}")
