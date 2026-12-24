_from meshlink.meshcore_transport import MeshCoreTransport

class MeshCoreNode:
    def __init__(self, transport: MeshCoreTransport):
        self.transport = transport

    def send_message(self, text: str):
        """Broadcast a text message over MeshCore."""
        data = text.encode('utf-8')
        self.transport.send_raw_packet(data)

    def ping_node(self) -> bool:
        """Send MeshCore Ping (SetHardware 0x17). Returns True if Pong (ack) received."""
        return self.transport.ping()

    def get_version(self) -> int:
        """Get firmware version via SetHardware 0x11."""
        return self.transport.get_version()

    def get_device_name(self) -> str:
        """Retrieve device name (SetHardware 0x16)."""
        return self.transport.get_device_name()

    def get_stats(self):
        """Get (rx, tx, err) stats via SetHardware 0x12."""
        return self.transport.get_stats()