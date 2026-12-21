from meshlink.commands.command import Command


class VersionCommand(Command):

    def execute(self, args=None):

        print("[TX] MeshLink v0.0.1")