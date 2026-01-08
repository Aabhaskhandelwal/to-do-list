from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()

todos = []  # in-memory todo list
clients = set()  # connected clients


@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    clients.add(ws)

    # send existing todos to new client
    await ws.send_json(todos)

    try:
        while True:
            todo = await ws.receive_text()
            todos.append(todo)

            # broadcast to all clients
            for client in clients:
                await client.send_json(todos)

    except WebSocketDisconnect:
        clients.remove(ws)
