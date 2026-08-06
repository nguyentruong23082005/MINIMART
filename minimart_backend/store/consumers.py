import json
import logging

from channels.db import database_sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer

from store.middleware import get_user_from_token
from store.models import SupportTicket
from store.services.support_service import SupportService

logger = logging.getLogger(__name__)
MAX_MESSAGE_LENGTH = 5000


class SupportConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = None
        self.room_name = None

        if self.channel_layer is None:
            logger.error("CHANNEL_LAYERS is not configured in settings.py")
            await self.close()
            return

        await self.accept()

    async def disconnect(self, close_code):
        if self.room_name:
            await self.channel_layer.group_discard(self.room_name, self.channel_name)

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
        except json.JSONDecodeError:
            logger.warning("WS received invalid JSON.")
            return

        msg_type = data.get("type")

        if msg_type == "auth":
            await self._handle_auth(data)
            return

        if not self.user or self.user.is_anonymous:
            logger.warning("WS received message before auth; ignoring.")
            return

        if msg_type == "message":
            await self._handle_message(data)
            return

    async def _handle_auth(self, data):
        token = data.get("token")
        if not token:
            await self.close()
            return

        user = await get_user_from_token(token)
        if not user or user.is_anonymous:
            logger.warning("WS auth failed; closing connection.")
            await self.close()
            return

        self.user = user
        self.room_name = f"support_{self.user.id}"
        await self.channel_layer.group_add(self.room_name, self.channel_name)
        logger.info("WS connected: user_id=%s room=%s", self.user.id, self.room_name)
        await self.send(text_data=json.dumps({"type": "auth_success"}))

    async def _handle_message(self, data):
        message_text = data.get("message", "")
        if not message_text.strip():
            await self.send(text_data=json.dumps({
                "type": "error",
                "message": "Message cannot be empty.",
            }))
            return

        if len(message_text) > MAX_MESSAGE_LENGTH:
            await self.send(text_data=json.dumps({
                "type": "error",
                "message": f"Message cannot exceed {MAX_MESSAGE_LENGTH} characters.",
            }))
            return

        await self._save_user_message(message_text.strip())

    @database_sync_to_async
    def _save_user_message(self, message_text):
        ticket, _ = SupportTicket.objects.get_or_create(user=self.user)
        return SupportService.send_message(ticket, self.user, False, message_text)

    async def notify_new_msg(self, event):
        payload = {
            "type": "new_message",
            "message": event.get("message", "reload"),
        }
        if event.get("payload"):
            payload["data"] = event["payload"]
        await self.send(text_data=json.dumps(payload))
