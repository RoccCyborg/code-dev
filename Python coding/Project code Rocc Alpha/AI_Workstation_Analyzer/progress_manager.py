class ProgressManager:

    def __init__(
        self,
        callback=None
    ):
        self.callback = callback

    def update(
        self,
        progress,
        message
    ):

        if self.callback:

            self.callback(
                progress,
                message
            )
