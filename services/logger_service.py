from datetime import datetime


class Logger:

    RESET = "\033[0m"

    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"

    @staticmethod
    def _log(
        level: str,
        color: str,
        message: str
    ):

        now = datetime.now().strftime("%H:%M:%S")

        print(
            f"{color}[{now}] [{level}] {message}{Logger.RESET}"
        )

    @classmethod
    def info(
        cls,
        message: str
    ):

        cls._log(
            "INFO",
            cls.BLUE,
            message
        )

    @classmethod
    def success(
        cls,
        message: str
    ):

        cls._log(
            "SUCCESS",
            cls.GREEN,
            message
        )

    @classmethod
    def warning(
        cls,
        message: str
    ):

        cls._log(
            "WARNING",
            cls.YELLOW,
            message
        )

    @classmethod
    def error(
        cls,
        message: str
    ):

        cls._log(
            "ERROR",
            cls.RED,
            message
        )

    @classmethod
    def debug(
        cls,
        message: str
    ):

        cls._log(
            "DEBUG",
            cls.CYAN,
            message
        )
