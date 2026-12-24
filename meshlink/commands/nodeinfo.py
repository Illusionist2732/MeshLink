# commands/nodeinfo.py
from meshlink.commands.command import Command

class NodeInfoCommand(Command):
    def __init__(self, node):
        self.node = node
    def execute(self, args=None):
        name = self.node.get_device_name()
        ver = self.node.get_version()
        return f"Node: {name}, Version: {ver}"