from meshlink.logger import Logger

class MeshLinkServer:

    VERSION = "0.0.1"

    def __init__(self):

        self.log = Logger()

        self.log.info(f"MeshLink v{self.VERSION}")

    def start(self):

        self.log.info("Server started.")
        