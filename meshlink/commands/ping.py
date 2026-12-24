# commands/ping.py
from meshlink.commands.command import Command

class PingCommand(Command):
    def execute(self, args=None):
        return "pong"