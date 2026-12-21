from dataclasses import dataclass
from datetime import datetime


@dataclass
class Message:
    """
    Represents one message traveling through MeshLink.
    """

    sender: str
    destination: str
    payload: str
    timestamp: datetime