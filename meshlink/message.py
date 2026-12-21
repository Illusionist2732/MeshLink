from dataclasses import dataclass
from datetime import datetime


@dataclass
class Message:
    """
    Represents one message moving through MeshLink.

    Every request, whether it comes from a radio, keyboard,
    or future transport, will become one of these.
    """

    sender: str
    destination: str
    payload: str
    timestamp: datetime