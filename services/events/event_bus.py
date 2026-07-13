class EventBus:

    _listeners = {}

    @classmethod
    def subscribe(
        cls,
        event: str,
        callback
    ):

        cls._listeners.setdefault(
            event,
            []
        ).append(callback)

    @classmethod
    async def emit(
        cls,
        event: str,
        *args,
        **kwargs
    ):

        for callback in cls._listeners.get(
            event,
            []
        ):

            await callback(
                *args,
                **kwargs
            )
