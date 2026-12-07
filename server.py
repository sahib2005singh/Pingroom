import asyncio
from websockets.asyncio.server import serve
import datetime

clients = set()

async def echo(websockets):
    try:
        clients.add(websockets)
        await websockets.send(f"Client added. Total number of clients: {len(clients)}")
        async for message in websockets:
            await websockets.send(message)

    finally:
        clients.remove(websockets)
        print(f"Remaining clients: {len(clients)}")

async def main():
    server = await serve(echo,"localhost",8777)
    await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())
