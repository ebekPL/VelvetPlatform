class Navigator:

    _history = {}

    @classmethod
    def push(cls, user_id, embed, view):

        cls._history.setdefault(user_id, []).append(
            (embed, view)
        )

    @classmethod
    def back(cls, user_id):

        history = cls._history.get(user_id)

        if not history:
            return None

        if len(history) <= 1:
            return history[0]

        history.pop()

        return history[-1]

    @classmethod
    def clear(cls, user_id):

        cls._history.pop(user_id, None)
