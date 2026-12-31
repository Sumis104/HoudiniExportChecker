import dataclasses
import enum

class Judge(enum.Enum):
    WARNING = 0
    ERROR = 1

@dataclasses.dataclass
class CheckResult:
    objname : str
    checkitem : str
    judge : Judge
    problem : str
    fix : str
