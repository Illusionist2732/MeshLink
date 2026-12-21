from datetime import datetime

from meshlink.message import Message


msg = Message(
    sender="Laptop",
    destination="Server",
    payload="ping",
    timestamp=datetime.now()
)

print(msg)