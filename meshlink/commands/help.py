from meshlink.commands.command import Command


class HelpCommand(Command):

    def execute(self, args=None):

        print("[TX] Available Commands")

        print("  ping")
        print("  help")
        print("  status")
        print("  version")
        print("  whoami")
        print("  uptime")
        print("  time")
        print("  echo")