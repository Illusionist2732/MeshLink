from meshlink.commands.command import Command


class EchoCommand(Command):

    def execute(self, args=None):

        if args:
            print(args)

        else:
            print("[TX] Nothing to echo.")