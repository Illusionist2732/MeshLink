from meshcore import MeshCore

from meshlink.config import PORT, BAUD


class MeshCoreBackend:

    def __init__(self):
        self.mc = None

    async def connect(self):
        print(f"[INFO] Connecting to {PORT} @ {BAUD}")

        self.mc = await MeshCore.create_serial(
            PORT,
            baudrate=BAUD
        )

        if self.mc is None:
            raise RuntimeError("Failed to connect to MeshCore")

        print("[INFO] Connected!")

    async def disconnect(self):
        if self.mc:
            await self.mc.disconnect()

    def subscribe(self, event_type, callback):
        self.mc.subscribe(event_type, callback)

    async def load_contacts(self):
        await self.mc.commands.get_contacts()

    def get_contacts(self):
        return self.mc.contacts

    def get_self_info(self):
        return self.mc.self_info

    async def get_radio_stats(self):
        await self.mc.commands.get_stats_core()
        await self.mc.commands.get_stats_radio()
        await self.mc.commands.get_stats_packets()