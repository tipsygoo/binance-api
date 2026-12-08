import json
import aiohttp
import asyncio

from typing import Callable, Optional, Any
from collections import defaultdict
from aiohttp import ClientWebSocketResponse
from multiprocessing import Queue

MpQueueType = Queue  # alias for clarity

class BinanceWssClient:
    """_summary_
    """

    def __init__(self, url: str = "wss://stream.binance.com:9443", mp_queue: Optional[MpQueueType] = None) -> None:
        """
        _summary_

        _description_

        Parameters
        ----------
        url : str, optional
            _description_, by default "wss://stream.binance.com:9443"
        mp_queue : MpQueue[dict], optional
            _description_, by default None
        """
        self.url = url
        self.control_q = asyncio.Queue()
        self.callbacks = defaultdict(list)  # {stream_name: [callback_fn, ...]}
        self.mp_queue = mp_queue
    
    def register_callback(self, stream_name: str, callback: Callable[[dict], Any]) -> None:
        """
        Register a function to handle messages from a specific stream.

        _description_

        Parameters
        ----------
        stream_name : str
            _description_
        callback : Callable[[dict], Any]
            _description_
        """
        self.callbacks[stream_name].append(callback)

    async def _control_handler(self, ws: ClientWebSocketResponse) -> None:
        """
        _summary_

        _description_

        Parameters
        ----------
        ws : ClientWebSocketResponse
            _description_
        """
        while True:
            cmd = await self.control_q.get()
            await ws.send_json(cmd)

    async def _stream_handler(self) -> None:
        """_summary_"""

        async with aiohttp.ClientSession() as session:
            async with session.ws_connect(self.url) as ws:
                asyncio.create_task(self._control_handler(ws))
                while True:
                    msg = await ws.receive_json()
                    if msg.type == aiohttp.WSMsgType.TEXT:
                        data = json.loads(msg.data)
                        payload = data.get("data", data)

                        # Identify the stream
                        stream_name = payload.get("s", "").lower() + "@" + payload.get("e", "").lower()
                        # Call registered callbacks for this stream
                        for cb in self.callbacks.get(stream_name, []):
                            cb(payload)

                        # Push to multiprocessing queue if enabled
                        if self.mp_queue:
                            self.mp_queue.put(payload)
    
    async def start(self) -> None:
        """_summary_"""
        await self._stream_handler()

    async def subscribe(self, streams: list[str], request_id: int = 1) -> None:
        """Subscribe to one or more streams."""
        await self.control_q.put({
            "method": "SUBSCRIBE",
            "params": streams,
            "id": request_id
        })
    
    async def unsubscribe(self, streams: list[str], request_id: int = 2) -> None:
        """Unsubscribe from one or more streams."""
        await self.control_q.put({
            "method": "UNSUBSCRIBE",
            "params": streams,
            "id": request_id
        })