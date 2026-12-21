from meshlink.commands.command import Command


class StatusCommand(Command):

    def execute(self, args=None):

        print("[TX] Server Status")

        print("Running")