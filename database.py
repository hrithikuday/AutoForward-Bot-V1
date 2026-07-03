import json
import os
import asyncio
from config import Config

async def mongodb_version():
    return "LocalJSON v1.0"

class AsyncCursor:
    def __init__(self, items):
        self.items = items
        self.index = 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.index >= len(self.items):
            raise StopAsyncIteration
        item = self.items[self.index]
        self.index += 1
        return item

class Database:
    def __init__(self, uri=None, database_name=None):
        self.filepath = "db.json"
        self.lock = asyncio.Lock()
        self._load()

    def _load(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    self.data = json.load(f)
            except Exception:
                self.data = {}
        else:
            self.data = {}

        if "users" not in self.data:
            self.data["users"] = []
        if "bots" not in self.data:
            self.data["bots"] = []
        if "notify" not in self.data:
            self.data["notify"] = []
        if "channels" not in self.data:
            self.data["channels"] = []

    def _save(self):
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(self.data, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"Error saving database: {e}")

    # User operations
    def new_user(self, id, name):
        return dict(
            id = int(id),
            name = name,
            ban_status=dict(
                is_banned=False,
                ban_reason="",
            ),
        )

    async def add_user(self, id, name):
        async with self.lock:
            self._load()
            if not any(u["id"] == int(id) for u in self.data["users"]):
                self.data["users"].append(self.new_user(id, name))
                self._save()

    async def is_user_exist(self, id):
        async with self.lock:
            self._load()
            return any(u["id"] == int(id) for u in self.data["users"])

    async def total_users_bots_count(self):
        async with self.lock:
            self._load()
            return len(self.data["users"]), len(self.data["bots"])

    async def total_channels(self):
        async with self.lock:
            self._load()
            return len(self.data["channels"])

    async def remove_ban(self, id):
        async with self.lock:
            self._load()
            for u in self.data["users"]:
                if u["id"] == int(id):
                    u["ban_status"] = {"is_banned": False, "ban_reason": ""}
                    break
            self._save()

    async def ban_user(self, user_id, ban_reason="No Reason"):
        async with self.lock:
            self._load()
            for u in self.data["users"]:
                if u["id"] == int(user_id):
                    u["ban_status"] = {"is_banned": True, "ban_reason": ban_reason}
                    break
            self._save()

    async def get_ban_status(self, id):
        default = dict(
            is_banned=False,
            ban_reason=''
        )
        async with self.lock:
            self._load()
            for u in self.data["users"]:
                if u["id"] == int(id):
                    return u.get("ban_status", default)
            return default

    async def get_all_users(self):
        async with self.lock:
            self._load()
            return AsyncCursor(list(self.data["users"]))

    async def delete_user(self, user_id):
        async with self.lock:
            self._load()
            self.data["users"] = [u for u in self.data["users"] if u["id"] != int(user_id)]
            self._save()

    async def get_banned(self):
        async with self.lock:
            self._load()
            return [u["id"] for u in self.data["users"] if u.get("ban_status", {}).get("is_banned")]

    async def update_configs(self, id, configs):
        async with self.lock:
            self._load()
            for u in self.data["users"]:
                if u["id"] == int(id):
                    u["configs"] = configs
                    break
            self._save()

    async def get_configs(self, id):
        default = {
            'caption': None,
            'duplicate': True,
            'forward_tag': False,
            'file_size': 0,
            'size_limit': None,
            'extension': None,
            'keywords': None,
            'protect': None,
            'button': None,
            'db_uri': None,
            'filters': {
               'poll': True,
               'text': True,
               'audio': True,
               'voice': True,
               'video': True,
               'photo': True,
               'document': True,
               'animation': True,
               'sticker': True
            }
        }
        async with self.lock:
            self._load()
            for u in self.data["users"]:
                if u["id"] == int(id):
                    return u.get("configs", default)
            return default

    # Bot operations
    async def add_bot(self, datas):
        async with self.lock:
            self._load()
            if not any(b["user_id"] == int(datas["user_id"]) for b in self.data["bots"]):
                self.data["bots"].append(datas)
                self._save()

    async def remove_bot(self, user_id):
        async with self.lock:
            self._load()
            self.data["bots"] = [b for b in self.data["bots"] if b["user_id"] != int(user_id)]
            self._save()

    async def get_bot(self, user_id: int):
        async with self.lock:
            self._load()
            for b in self.data["bots"]:
                if b["user_id"] == int(user_id):
                    return b
            return None

    async def is_bot_exist(self, user_id):
        async with self.lock:
            self._load()
            return any(b["user_id"] == int(user_id) for b in self.data["bots"])

    # Channel operations
    async def in_channel(self, user_id: int, chat_id: int) -> bool:
        async with self.lock:
            self._load()
            return any(c["user_id"] == int(user_id) and c["chat_id"] == int(chat_id) for c in self.data["channels"])

    async def add_channel(self, user_id: int, chat_id: int, title, username):
        if await self.in_channel(user_id, chat_id):
            return False
        async with self.lock:
            self._load()
            self.data["channels"].append({
                "user_id": int(user_id),
                "chat_id": int(chat_id),
                "title": title,
                "username": username
            })
            self._save()
            return True

    async def remove_channel(self, user_id: int, chat_id: int):
        if not await self.in_channel(user_id, chat_id):
            return False
        async with self.lock:
            self._load()
            self.data["channels"] = [c for c in self.data["channels"] if not (c["user_id"] == int(user_id) and c["chat_id"] == int(chat_id))]
            self._save()
            return True

    async def get_channel_details(self, user_id: int, chat_id: int):
        async with self.lock:
            self._load()
            for c in self.data["channels"]:
                if c["user_id"] == int(user_id) and c["chat_id"] == int(chat_id):
                    return c
            return None

    async def get_user_channels(self, user_id: int):
        async with self.lock:
            self._load()
            return [c for c in self.data["channels"] if c["user_id"] == int(user_id)]

    async def get_filters(self, user_id):
        filters = []
        flt = (await self.get_configs(user_id))['filters']
        for k, v in flt.items():
            if v == False:
                filters.append(str(k))
        return filters

    # Forwarding operations
    async def add_frwd(self, user_id):
        async with self.lock:
            self._load()
            self.data["notify"].append({"user_id": int(user_id)})
            self._save()

    async def rmve_frwd(self, user_id=0, all=False):
        async with self.lock:
            self._load()
            if all:
                self.data["notify"] = []
            else:
                self.data["notify"] = [n for n in self.data["notify"] if n["user_id"] != int(user_id)]
            self._save()

    async def get_all_frwd(self):
        async with self.lock:
            self._load()
            return AsyncCursor(list(self.data["notify"]))

db = Database(Config.DATABASE_URI, Config.DATABASE_NAME)
