from datetime import datetime

from meshlink.commands.command import Command


class TimeCommand(Command):

    def execute(self, args=None):

        print(datetime.now())