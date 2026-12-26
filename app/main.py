class IntegerRange:
    def __init__(
        self,
        min_value: int | None = None,
        max_value: int | None = None,
    ) -> None:
        self.min_value = min_value
        self.max_value = max_value

    def __set_name__(self, owner: type, name: str) -> None:
        self.protected_name = "_" + name

    def __get__(
        self, instance: object, owner: type | None = None
    ) -> int:
        if instance is None:
            return self
        return getattr(instance, self.protected_name)

    def __set__(self, instance: object, value: int) -> None:
        if type(value) is not int:
            raise TypeError("Value should be integer")
        if self.min_value is not None and value < self.min_value:
            raise ValueError(
                f"Value should not be less than {self.min_value}"
            )
        if self.max_value is not None and value > self.max_value:
            raise ValueError(
                f"Value should not be greater than {self.max_value}"
            )
        setattr(instance, self.protected_name, value)


class Visitor:
    age = IntegerRange(min_value=0, max_value=120)
    weight = IntegerRange(min_value=0, max_value=200)
    height = IntegerRange(min_value=0, max_value=250)

    def __init__(self, age: int, weight: int, height: int) -> None:
        self.age = age
        self.weight = weight
        self.height = height


class SlideLimitationValidator:
    def __init__(
        self,
        age_limit: int | None = None,
        weight_limit: int | None = None,
        height_limit: int | None = None,
    ) -> None:
        self.age_limit = age_limit
        self.weight_limit = weight_limit
        self.height_limit = height_limit

    def validate(self, visitor: Visitor) -> bool:
        if (
            self.age_limit is not None
            and visitor.age < self.age_limit
        ):
            return False
        if (
            self.weight_limit is not None
            and visitor.weight > self.weight_limit
        ):
            return False
        if (
            self.height_limit is not None
            and visitor.height < self.height_limit
        ):
            return False
        return True


class ChildrenSlideLimitationValidator(SlideLimitationValidator):
    def __init__(self) -> None:
        super().__init__(age_limit=6, weight_limit=40, height_limit=120)


class AdultSlideLimitationValidator(SlideLimitationValidator):
    def __init__(self) -> None:
        super().__init__(
            age_limit=16, weight_limit=120, height_limit=160
        )


class Slide:
    def __init__(
        self, name: str, validator: SlideLimitationValidator
    ) -> None:
        self.name = name
        self.validator = validator

    def can_ride(self, visitor: Visitor) -> bool:
        return self.validator.validate(visitor)
