from __future__ import annotations
from abc import ABC, abstractmethod

class IntegerRange:

    def __init__(self, min_amount: int | float, max_amount: int | float) -> None:
        self.min_amount = min_amount
        self.max_amount = max_amount

    def __set_name__(self, owner, name: str) -> None:
        self.public_name = name
        self.protected_name = "_" + name

    def __get__(self, instance, owner) -> int | float:
        if instance is None:
            return self
        getattr(instance, self.protected_name)

    def __set__(self, instance, value: int | float) -> None:
        if not isinstance(value, (int, float)):
            raise TypeError
        if value < self.min_amount or value > self.max_amount:
            raise ValueError
        setattr(instance, self.protected_name, value)


class Visitor:

    def __init__(self, name: str, age: int, weight: int | float, height: int | float) -> None:
        self.name = name
        self.age = age
        self.weight = weight
        self.height = height

class SlideLimitationValidator(ABC):
    def __init__(self, age: int, weight: int, height: int | float) -> None:
        self.age = age
        self.weight = weight
        self.height = height

class ChildrenSlideLimitationValidator(SlideLimitationValidator):
    pass

class AdultSlideLimitationValidator(SlideLimitationValidator):
    pass

class Slide():
    def __init__(self, name: str, limitation_class: ChildrenSlideLimitationValidator | AdultSlideLimitationValidator):

