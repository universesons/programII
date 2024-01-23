import asyncio
import websocket

async def handle_message(websocket, message):
    # 处理 WebSocket 连接
    print(message)

async def main():
    # 创建 WebSocket 服务器
    server = websocket.serve(handle_message, "localhost", 8000)

    # 启动 WebSocket 服务器
    await server.start()

    # 阻塞主线程
    await asyncio.sleep(None)

if __name__ == "__main__":
    asyncio.run(main())
