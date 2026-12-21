from meshlink.dispatcher import Dispatcher
from meshlink.logger import Logger
from meshlink.transport import MockTransport

class MeshLinkServer:

    VERSION = "0.0.1"

    def __init__(self):

        self.log = Logger()
        self.dispatcher = Dispatcher()
        self.transport = MockTransport()

        self.log.info(f"MeshLink v{self.VERSION}")

    def start(self):

        self.log.info("Server started.")
        
        while True:
            message = self.transport.receive()
            self.dispatcher.handle(message)
        
        