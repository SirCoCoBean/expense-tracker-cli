from dataclasses import asdict, dataclass


@dataclass
class Expense:
    id: int
    category: str
    amount: float
    description: str
    expense_date: str

    def to_dict(self) -> dict[str, int | str | float]:  ### change object to dictionary
        return asdict(self)

    @classmethod
    def from_dict(
        cls, data: dict[str, int | str | float]
    ) -> "Expense":  ### turns JSON object back to Expense Object
        return cls(
            id=int(data["id"]),
            category=str(data["category"]),
            amount=float(data["amount"]),
            description=str(data["description"]),
            expense_date=str(data["expense_date"]),
        )
