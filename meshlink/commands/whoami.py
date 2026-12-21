import platform

from meshlink.commands.command import Command


class WhoAmICommand(Command):

    def execute(self, args=None):

        print("[TX] Host Information")

        print(f"Hostname : {platform.node()}")
        print(f"System   : {platform.system()}")
        print(f"Release  : {platform.release()}")