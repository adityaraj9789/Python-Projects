import MetaTrader5 as mt5
import pandas as pd
import time
from datetime import datetime
import ta

# Initialize MT5 connection
if not mt5.initialize():
    print("initialize() failed:", mt5.last_error())
    quit()

# Settings
symbol = "EURUSD"
lot = 0.1
magic_number = 123456

# Ensure symbol is available
if not mt5.symbol_select(symbol, True):
    print(f"Failed to select {symbol}")
    mt5.shutdown()
    quit()

# Fetch market data
def get_data():
    rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M15, 0, 500)
    df = pd.DataFrame(rates)
    df['time'] = pd.to_datetime(df['time'], unit='s')
    return df

# Apply indicators
def apply_indicators(df):
    df['EMA20'] = df['close'].ewm(span=20, adjust=False).mean()
    df['EMA50'] = df['close'].ewm(span=50, adjust=False).mean()
    df['RSI'] = ta.momentum.RSIIndicator(close=df['close'], window=14).rsi()
    return df

# Check if position is already open
def has_open_position():
    positions = mt5.positions_get(symbol=symbol)
    return len(positions) > 0

# Place an order
def send_order(order_type):
    tick = mt5.symbol_info_tick(symbol)
    price = tick.ask if order_type == "buy" else tick.bid

    sl = price - 0.0020 if order_type == "buy" else price + 0.0020
    tp = price + 0.0040 if order_type == "buy" else price - 0.0040

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": lot,
        "type": mt5.ORDER_TYPE_BUY if order_type == "buy" else mt5.ORDER_TYPE_SELL,
        "price": price,
        "sl": sl,
        "tp": tp,
        "deviation": 10,
        "magic": magic_number,
        "comment": "EMA_RSI_Bot",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)
    if result.retcode != mt5.TRADE_RETCODE_DONE:
        print(f"Trade failed: {result.retcode}")
    else:
        print(f"{order_type.upper()} Order placed at {price} — TP: {tp}, SL: {sl}")

# Trading decision
def check_trade_signal():
    df = get_data()
    df = apply_indicators(df)
    latest = df.iloc[-1]

    buy_signal = latest['EMA20'] > latest['EMA50'] and latest['RSI'] < 30
    sell_signal = latest['EMA20'] < latest['EMA50'] and latest['RSI'] > 70

    if has_open_position():
        print(f"{datetime.now()} → Position already open.")
    elif buy_signal:
        print(f"{datetime.now()} → Buy Signal Detected")
        send_order("buy")
    elif sell_signal:
        print(f"{datetime.now()} → Sell Signal Detected")
        send_order("sell")
    else:
        print(f"{datetime.now()} → No Trade Signal")

# Run every 15 minutes
try:
    while True:
        check_trade_signal()
        time.sleep(900)  # 15 minutes
except KeyboardInterrupt:
    print("Stopped by user.")
finally:
    mt5.shutdown()
