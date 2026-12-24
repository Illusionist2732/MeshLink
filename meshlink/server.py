# meshlink/server.py
import logging
from meshlink.meshcore_transport import MeshCoreTransport
from meshlink.dispatcher import Dispatcher
from meshlink.message import Message
from meshlink.config import PORT, BAUD


class MeshLinkServer:
    def __init__(self):
        logging.basicConfig(
            level=logging.INFO,
            format="[%(levelname)s] %(message)s"
        )
        self.log = logging.getLogger("MeshLink")

        self.log.info(f"Opening MeshCore on {PORT} @ {BAUD} baud...")
        self.transport = MeshCoreTransport(PORT, BAUD)
        self.dispatcher = Dispatcher()

        self.log.info("Serial connection established.")

        try:
            name = self.transport.get_device_name()
            version = self.transport.get_version()
            stats = self.transport.get_stats()

            self.log.info(f"Node Name: {name}")
            self.log.info(f"Firmware : {version}")
            if stats:
                self.log.info(f"Stats    : rx={stats[0]} tx={stats[1]} err={stats[2]}")
        except Exception as e:
            self.log.warning(f"Couldn't query node information: {e}")

    def start(self):
        self.log.info("MeshLink server running.")
        self.log.info("Waiting for packets...")

        try:
            while True:
                raw = self.transport.receive_packet()
                if raw is None:
                    continue

                text = raw.decode("utf-8", errors="ignore").strip()
                self.log.info(f"[RX] {text}")

                msg = Message(
                    sender="MeshCore",
                    destination="Server",
                    payload=text
                )
                self.dispatcher.handle(msg)

        except KeyboardInterrupt:
            self.log.info("Stopping MeshLink...")
        finally:
            self.transport.close()
            self.log.info("Serial port closed.")