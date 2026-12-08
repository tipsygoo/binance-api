import asyncio
from multiprocessing import Queue as MpQueue

from binance_api.ws.wss import BinanceWssClient

async def main():
    mp_q = MpQueue()

    client = BinanceWssClient(mp_queue=mp_q)
    asyncio.create_task(client.start())

    # Subscribe to multiple kline streams
    await client.subscribe([
        "btcusdt@kline_1m",
        "ethusdt@kline_1m"
    ])

    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())
