from channels.generic.websocket import AsyncWebsocketConsumer
import json

from .ot_engine import transform_operation
from .redis_store import apply_operation

class SheetConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.sheet_id = self.scope["url_route"]["kwargs"]["sheet_id"]
        self.room_group_name = f"sheet_{self.sheet_id}"

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()
        print("WS CONNECTED:", self.room_group_name)

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        print("WS RECEIVED:", text_data)
        op = json.loads(text_data)

        op = transform_operation(self.sheet_id, op)
        apply_operation(self.sheet_id, op)

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "broadcast_op",
                "operation": op
            }
        )

    async def broadcast_op(self, event):
        print("WS BROADCAST:", event["operation"])
        await self.send(text_data=json.dumps(event["operation"]))
