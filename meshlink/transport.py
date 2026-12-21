from datetime import datetime

from meshlink.message import Message


class MockTransport:

    def receive(self):

        text = input("> ")

        return Message(
            sender="Laptop",
            destination="Server",
            payload=text,
            timestamp=datetime.now()
        )