import dataclasses
import enum

class Judge(enum.Enum):
    PASS = 0
    WARNING = 1
    ERROR = 2

@dataclasses.dataclass
class CheckResult:
    objname : str
    checkitem : str
    judge : Judge
    problem : str
    fix : str
