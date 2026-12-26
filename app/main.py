from typing import Any


class IntegerRange:
    def __init__(
        self, min_amount: int = None, max_amount: int = None
    ) -> None:
        self.min_amount = min_amount
        self.max_amount = max_amount

    def __set_name__(self, owner: type, name: str) -> None:
        self.protected_name = "_" + name

    def __get__(self, obj: Any, objtype: type = None) -> Any:
        if obj is None:
            return self
        return getattr(obj, self.protected_name)

    def __set__(self, obj: Any, value: Any) -> None:
        if type(value) is not int:
            raise TypeError("Value should be integer")
        if self.min_amount is not None and value < self.min_amount:
            raise ValueError(
                f"Value should not be less than {self.min_amount}"
            )
        if self.max_amount is not None and value > self.max_amount:
            raise ValueError(
                f"Value should not be greater than {self.max_amount}"
            )
        setattr(obj, self.protected_name, value)


class Visitor:
    def __init__(
        self, name: str, age: int, weight: int, height: int
    ) -> None:
        self.name = name
        self.age = age
        self.weight = weight
        self.height = height


class SlideLimitationValidator:
    age = IntegerRange()
    weight = IntegerRange()
    height = IntegerRange()

    def __init__(self, age: int, weight: int, height: int) -> None:
        self.age = age
        self.weight = weight
        self.height = height


class ChildrenSlideLimitationValidator(SlideLimitationValidator):
    age = IntegerRange(min_amount=4, max_amount=14)
    weight = IntegerRange(min_amount=20, max_amount=50)
    height = IntegerRange(min_amount=80, max_amount=120)


class AdultSlideLimitationValidator(SlideLimitationValidator):
    age = IntegerRange(min_amount=14, max_amount=60)
    weight = IntegerRange(min_amount=50, max_amount=120)
    height = IntegerRange(min_amount=120, max_amount=220)


class Slide:
    def __init__(
        self,
        name: str,
        limitation_class: type[SlideLimitationValidator],
    ) -> None:
        self.name = name
        self.limitation_class = limitation_class

    def can_access(self, visitor: Visitor) -> bool:
        try:
            self.limitation_class(
                visitor.age, visitor.weight, visitor.height
            )
        except (TypeError, ValueError):
            return False
        return True
