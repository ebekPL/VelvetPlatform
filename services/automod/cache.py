from collections import defaultdict
from collections import deque

import time


class AutoModCache:

    def __init__(self):

        self.messages = defaultdict(
            lambda: deque(maxlen=25)
        )

    def add(
        self,
        user_id: int,
        content: str
    ):

        self.messages[user_id].append(
            (
                time.time(),
                content
            )
        )

    def get(
        self,
        user_id: int
    ):

        return list(
            self.messages[user_id]
        )

    def clear(
        self,
        user_id: int
    ):

        self.messages.pop(
            user_id,
            None
        )
