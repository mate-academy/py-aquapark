from __future__ import annotations
from abc import ABC


class IntegerRange:

    def __init__(self,
                 min_amount: int | float,
                 max_amount: int | float) -> None:
        self.min_amount = min_amount
        self.max_amount = max_amount

    def __set_name__(self, owner: SlideLimitationValidator, name: str) -> None:
        self.public_name = name
        self.protected_name = "_" + name

    def __get__(self,
                instance: SlideLimitationValidator,
                owner: type) -> int | float:
        if instance is None:
            return self
        return getattr(instance, self.protected_name)

    def __set__(self,
                instance: SlideLimitationValidator,
                value: int | float) -> None:
        if not isinstance(value, (int, float)):
            raise TypeError
        if value < self.min_amount or value > self.max_amount:
            raise ValueError
        setattr(instance, self.protected_name, value)


class Visitor:

    def __init__(self,
                 name: str,
                 age: int,
                 weight: int | float,
                 height: int | float) -> None:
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
    age = IntegerRange(4, 14)
    height = IntegerRange(80, 120)
    weight = IntegerRange(20, 50)


class AdultSlideLimitationValidator(SlideLimitationValidator):
    age = IntegerRange(14, 60)
    height = IntegerRange(120, 220)
    weight = IntegerRange(50, 120)


class Slide():

    def __init__(self, name: str,
                 limitation_class:
                 type[ChildrenSlideLimitationValidator
                      | AdultSlideLimitationValidator]) -> None:
        self.name = name
        self.limitation_class = limitation_class

    def can_access(self, visitor: Visitor) -> bool:
        try:
            self.limitation_class(
                age=visitor.age,
                weight=visitor.weight,
                height=visitor.height,
            )
            return True
        except (ValueError, TypeError):
            return False
