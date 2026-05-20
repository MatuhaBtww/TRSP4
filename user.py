from dataclasses import dataclass


@dataclass
class CustomExceptionA(Exception):
    message: str = "CustomExceptionA happened"


@dataclass
class CustomExceptionB(Exception):
    message: str = "CustomExceptionB happened"

