import asyncio
from websockets.asyncio.server import serve,broadcast
import datetime

clients = set()


async def echo(websockets):
    try:
        clients.add(websockets)
        broadcast(clients,f"Client added. Total number of clients: {len(clients)}")
        async for message in websockets:
            current = set()
            current.add(websockets)
            send_message_to = clients - current
            broadcast(send_message_to,message)


    finally:
        clients.remove(websockets)
        print(f"Remaining clients: {len(clients)}")

async def main():
    server = await serve(echo,"localhost",8777)
    await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())
