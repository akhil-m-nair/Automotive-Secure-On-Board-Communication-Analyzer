class Frame:

    def __init__(self,
                 timestamp,
                 can_id,
                 direction,
                 dlc,
                 is_canfd,
                 raw_payload):

        self.timestamp = timestamp
        self.can_id = can_id
        self.direction = direction
        self.dlc = dlc
        self.is_canfd = is_canfd
        self.raw_payload = raw_payload
