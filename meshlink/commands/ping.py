from meshlink.commands.command import Command


class PingCommand(Command):

    def execute(self):

        print("[TX] pong")