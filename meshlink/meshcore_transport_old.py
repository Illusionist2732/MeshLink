# meshlink/meshcore_transport.py
import serial
import threading
import time
from typing import Optional, Tuple

FEND = 0xC0
FESC = 0xDB
TFEND = 0xDC
TFESC = 0xDD


class MeshCoreTransport:
    """
    MeshCore KISS transport.

    - Opens a serial port at 115200 baud by default.
    - Sends/receives standard KISS frames.
    - Exposes small helper methods for MeshCore SetHardware commands.
    """

    def __init__(self, port: str, baudrate: int = 115200, timeout: float = 0.1):
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.ser: Optional[serial.Serial] = None
        self.lock = threading.Lock()
        self.rx_buffer = bytearray()

        # Open serial immediately so the server can fail fast if the port is wrong.
        self.connect()

    def connect(self) -> None:
        if self.ser and self.ser.is_open:
            return

        self.ser = serial.Serial(
            port=self.port,
            baudrate=self.baudrate,
            timeout=self.timeout,
            write_timeout=self.timeout,
        )

    def close(self) -> None:
        if self.ser and self.ser.is_open:
            self.ser.close()

    def _ensure_open(self) -> None:
        if not self.ser or not self.ser.is_open:
            self.connect()

    @staticmethod
    def _escape(payload: bytes) -> bytes:
        out = bytearray()
        for b in payload:
            if b == FEND:
                out.extend([FESC, TFEND])
            elif b == FESC:
                out.extend([FESC, TFESC])
            else:
                out.append(b)
        return bytes(out)

    @staticmethod
    def _unescape(payload: bytes) -> bytes:
        out = bytearray()
        i = 0
        while i < len(payload):
            b = payload[i]
            if b == FESC and i + 1 < len(payload):
                nxt = payload[i + 1]
                if nxt == TFEND:
                    out.append(FEND)
                    i += 2
                    continue
                if nxt == TFESC:
                    out.append(FESC)
                    i += 2
                    continue
            out.append(b)
            i += 1
        return bytes(out)

    def send_kiss_frame(self, cmd: int, data: bytes = b"") -> None:
        """
        Send a KISS frame.
        cmd is the low nibble command value.
        """
        self._ensure_open()

        type_byte = cmd & 0x0F
        frame = bytes([FEND, type_byte]) + self._escape(data) + bytes([FEND])

        with self.lock:
            self.ser.write(frame)
            self.ser.flush()

    def _read_frame(self) -> Optional[Tuple[int, bytes]]:
        """
        Read one KISS frame from the serial stream.
        Returns (cmd, data) or None on timeout.
        """
        self._ensure_open()

        while True:
            byte = self.ser.read(1)
            if not byte:
                return None

            b = byte[0]

            if b == FEND:
                if not self.rx_buffer:
                    # Start of a new frame.
                    continue

                frame = bytes(self.rx_buffer)
                self.rx_buffer.clear()

                if not frame:
                    continue

                type_byte = frame[0]
                cmd = type_byte & 0x0F
                data = self._unescape(frame[1:])
                return cmd, data

            self.rx_buffer.append(b)

    def receive_packet(self) -> Optional[bytes]:
        """
        Return a raw packet payload from a KISS DATA frame, or None on timeout.
        """
        while True:
            result = self._read_frame()
            if result is None:
                return None

            cmd, data = result
            if cmd == 0x00:
                return data

    def send_raw_packet(self, data_bytes: bytes) -> None:
        """Send raw payload as a KISS DATA frame."""
        self.send_kiss_frame(0x00, data_bytes)

    def send_command(self, subcmd: int, payload: bytes = b"", timeout: float = 1.0) -> Optional[bytes]:
        """
        Send a MeshCore SetHardware command and wait for a response.
        """
        self._ensure_open()

        frame_data = bytes([subcmd]) + payload
        self.send_kiss_frame(0x06, frame_data)

        deadline = time.time() + timeout
        while time.time() < deadline:
            result = self._read_frame()
            if result is None:
                continue

            cmd, data = result
            if cmd != 0x06 or not data:
                continue

            resp_code = data[0]
            if resp_code == (subcmd | 0x80):
                return data[1:]

            if resp_code == 0xF1:
                error_code = data[1] if len(data) > 1 else None
                raise RuntimeError(f"MeshCore error code: {error_code}")

        return None

    def ping(self) -> bool:
        resp = self.send_command(0x17)
        return resp is not None

    def get_device_name(self) -> Optional[str]:
        resp = self.send_command(0x16)
        if resp is not None:
            return resp.decode("utf-8", errors="ignore").strip("\x00").strip()
        return None

    def get_version(self) -> Optional[int]:
        resp = self.send_command(0x11)
        if resp:
            return resp[0]
        return None

    def get_stats(self):
        resp = self.send_command(0x12)
        if resp and len(resp) >= 12:
            rx = int.from_bytes(resp[0:4], "little")
            tx = int.from_bytes(resp[4:8], "little")
            err = int.from_bytes(resp[8:12], "little")
            return rx, tx, err
        return None