class Event(object):

    def __init__(
        self,
        event_type,
        description,
        index
    ):

        self.event_type = event_type
        self.description = description
        self.index = index

    def __str__(self):

        return (
            "[%s] index=%s description=%s"
            % (
                self.event_type,
                self.index,
                self.description
            )
        )
