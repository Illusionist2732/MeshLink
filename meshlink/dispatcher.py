from meshlink.commands.ping import PingCommand
from meshlink.commands.help import HelpCommand
from meshlink.commands.status import StatusCommand
from meshlink.commands.version import VersionCommand
from meshlink.commands.whoami import WhoAmICommand
from meshlink.commands.uptime import UptimeCommand
from meshlink.commands.time import TimeCommand
from meshlink.commands.echo import EchoCommand

class Dispatcher:

    def __init__(self):

       self.commands = {
        "ping": PingCommand(),
        "help": HelpCommand(),
        "status": StatusCommand(),
        "version": VersionCommand(),
        "whoami": WhoAmICommand(),
        "uptime": UptimeCommand(),
        "time": TimeCommand(),
        "echo": EchoCommand(),
}

    def handle(self, message):

        command = message.payload.lower()

        if command in self.commands:

            self.commands[command].execute()

        else:

            print(f"[TX] Unknown command: {command}")