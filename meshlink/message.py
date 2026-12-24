from dataclasses import dataclass


@dataclass
class Message:
    sender: str
    destination: str
    payload: str