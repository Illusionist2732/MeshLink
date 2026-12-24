# commands/echo.py
from meshlink.commands.command import Command

class EchoCommand(Command):
    def execute(self, args=None):
        if args:
            return args
        return "[TX] Nothing to echo."