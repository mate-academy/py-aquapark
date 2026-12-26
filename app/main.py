from abc import ABC, abstractmethod
from typing import Any


class Validator(ABC):
    def __set_name__(self, owner: type, name: str) -> None:
        self.protected_name = "_" + name

    def __get__(
        self, instance: object, owner: type | None = None
    ) -> Any:
        if instance is None:
            return self
        return getattr(instance, self.protected_name)

    def __set__(self, instance: object, value: Any) -> None:
        self.validate(value)
        setattr(instance, self.protected_name, value)

    @abstractmethod
    def validate(self, value: Any) -> None:
        pass


class Number(Validator):
    def __init__(
        self,
        minvalue: int | float | None = None,
        maxvalue: int | float | None = None,
    ) -> None:
        self.minvalue = minvalue
        self.maxvalue = maxvalue

    def validate(self, value: Any) -> None:
        if type(value) not in (int, float):
            raise TypeError("Value should be integer or float")
        if self.minvalue is not None and value < self.minvalue:
            raise ValueError(
                f"Value should not be less than {self.minvalue}"
            )
        if self.maxvalue is not None and value > self.maxvalue:
            raise ValueError(
                f"Value should not be greater than {self.maxvalue}"
            )


class OneOf(Validator):
    def __init__(self, *options: str) -> None:
        self.options = options

    def validate(self, value: Any) -> None:
        if value not in self.options:
            raise ValueError(f"Value should be one of {self.options}")


class Slide:
    name = OneOf("simple", "spiral", "kamikaze")
    height = Number(minvalue=2, maxvalue=50)
    speed = Number(minvalue=0)

    def __init__(
        self, name: str, height: int | float, speed: int | float
    ) -> None:
        self.name = name
        self.height = height
        self.speed = speed


class Pool:
    depth = Number(minvalue=0.5, maxvalue=5)
    temperature = Number(minvalue=20, maxvalue=30)
    capacity = Number(minvalue=1)

    def __init__(
        self,
        depth: int | float,
        temperature: int | float,
        capacity: int | float,
    ) -> None:
        self.depth = depth
        self.temperature = temperature
        self.capacity = capacity
