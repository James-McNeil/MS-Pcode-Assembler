import struct
from typing import TypeVar



T = TypeVar('T', bound='ModuleCache')


class ModuleCache():

    def __init__(self: T) -> None:
        self.libraries = []
        self.modules = []
        self.data = []
        self.identifiers = []
