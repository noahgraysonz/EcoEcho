from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Habit:
    name: str
    unit_co2_saving: float  # kg per action


@dataclass
class Log:
    habit: str
    ts: datetime
    count: int = 1
    note: Optional[str] = None

