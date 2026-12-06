from abc import ABC


class IntegerRange:
    def __init__(self, min_amount: int, max_amount: int) -> None:
        self.min_amount = min_amount
        self.max_amount = max_amount

    def __set_name__(self, owner: object, name: str) -> None:
        self.protected_name = "_" + name

    def __get__(self, instance: "SlideLimitationValidator", owner: str) -> str:
        return getattr(instance, self.protected_name)

    def __set__(self, instance: "SlideLimitationValidator",
                value: int) -> None:
        if not isinstance(value, int):
            raise TypeError("Value must be an integer")
        if value < self.min_amount or value > self.max_amount:
            raise ValueError("Po za skalą!")
        setattr(instance, self.protected_name, value)


class Visitor:
    def __init__(self,
                 name: str,
                 age: int,
                 height: int,
                 weight: int
                 ) -> None:
        self.name = name
        self.age = age
        self.weight = weight
        self.height = height


class SlideLimitationValidator(ABC):
    pass


class ChildrenSlideLimitationValidator(SlideLimitationValidator):
    age: IntegerRange = IntegerRange(min_amount=4, max_amount=14)
    height: IntegerRange = IntegerRange(min_amount=80, max_amount=120)
    weight: IntegerRange = IntegerRange(min_amount=20, max_amount=50)

    def __init__(self, age: int, weight: int, height: int) -> None:
        self.age = age
        self.weight = weight
        self.height = height


class AdultSlideLimitationValidator(SlideLimitationValidator):
    age: IntegerRange = IntegerRange(min_amount=14, max_amount=60)
    height: IntegerRange = IntegerRange(min_amount=120, max_amount=220)
    weight: IntegerRange = IntegerRange(min_amount=50, max_amount=120)

    def __init__(self, age: int, weight: int, height: int) -> None:
        self.age = age
        self.weight = weight
        self.height = height


class Slide:
    def __init__(self, name: str,
                 limitation_class: SlideLimitationValidator) -> None:
        self.name = name
        self.limitation_class = limitation_class

    def can_access(self, visitor: Visitor) -> bool:
        try:
            self.limitation_class(
                age=visitor.age,
                weight=visitor.weight,
                height=visitor.height
            )
        except Exception:
            return False

        return True
