# Trading Bot (Mock)

## Features
- Market & Limit Orders
- CLI input
- Logging
- Error handling

## Run

Market:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Note
## Note
Due to Binance API requiring identity verification (KYC),
order execution is simulated using mock responses.