# dispatcher.py
from meshlink.commands.ping import PingCommand
from meshlink.commands.echo import EchoCommand
# ... import other commands ...

class Dispatcher:
    def __init__(self):
        # Instantiate command objects (could inject MeshCoreNode if needed)
        self.commands = {
            "ping": PingCommand(),
            "echo": EchoCommand(),
            # ... other commands ...
        }

    def handle(self, message):
        text = message.payload.strip()
        if not text:
            return  # ignore empty
        parts = text.split(maxsplit=1)
        cmd = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""
        if cmd in self.commands:
            response = self.commands[cmd].execute(args)
            if response:
                # Here we would send via transport; for now, just log/print
                print(f"[TX] {response}")
        else:
            print(f"[TX] Unknown command: {cmd}")