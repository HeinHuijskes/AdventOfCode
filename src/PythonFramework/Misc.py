from datetime import datetime
import os


class TUI:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARN = '\033[93m'
    FAIL = '\033[91m'
    PURPLE = '\033[35m'
    WHITE = '\033[37m'
    # PURPLE = '\033[35m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

    def correct(self, string: str) -> str:
        return self.GREEN + string + self.ENDC

    def incorrect(self, string: str) -> str:
        return self.FAIL + string + self.ENDC


def getDate():
    now = datetime.now().date()
    year = now.year
    month = now.month
    day = now.day
    return day, month, year


def getTimeInHours():
    return datetime.now().hour


def getAbsolutePath(file):
    return os.path.dirname(file)
