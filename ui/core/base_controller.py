from ui.core.view_manager import ViewManager


class BaseController:

    @classmethod
    async def refresh(
        cls,
        interaction,
        embed,
        view
    ):

        await ViewManager.show(
            interaction,
            embed=embed,
            view=view
        )
