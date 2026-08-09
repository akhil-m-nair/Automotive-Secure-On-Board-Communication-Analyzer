from models.frame import Frame


class TestDataGenerator(object):

    @staticmethod
    def generate_counter_sequence():

        return list(range(20))

    @staticmethod
    def generate_freeze_sequence():

        return [
            0,
            1,
            2,
            3,
            3,
            3,
            3,
            3
        ]

    @staticmethod
    def generate_rollback_sequence():

        return [
            0,
            1,
            2,
            3,
            1,
            2,
            3,
            4
        ]

    @staticmethod
    def generate_duplicate_sequence():

        return [
            0,
            1,
            2,
            2,
            2,
            3,
            4
        ]

    @staticmethod
    def generate_normal_frames():

        frames = []

        timestamp = 0.0

        for counter in range(20):

            payload = [
                counter & 0xFF,
                0x11,
                0x22,
                0x33,
                0x44,
                0x55,
                0x66,
                0x77
            ]

            frames.append(
                Frame(
                    timestamp,
                    "100",
                    "Rx",
                    8,
                    False,
                    payload
                )
            )

            timestamp += 0.01

        return frames

    @staticmethod
    def generate_freeze_frames():

        frames = []

        timestamp = 0.0

        counters = [
            0,
            1,
            2,
            3,
            3,
            3,
            3,
            3
        ]

        for index, counter in enumerate(counters):

            payload = [
                counter,
                index,
                index + 1,
                index + 2,
                index + 3,
                index + 4,
                index + 5,
                index + 6
            ]

            frames.append(
                Frame(
                    timestamp,
                    "100",
                    "Rx",
                    8,
                    False,
                    payload
                )
            )

            timestamp += 0.01

        return frames

    @staticmethod
    def generate_rollback_frames():

        frames = []

        timestamp = 0.0

        counters = [
            0,
            1,
            2,
            3,
            1,
            2,
            3,
            4
        ]

        for index, counter in enumerate(counters):

            payload = [
                counter,
                index,
                index + 1,
                index + 2,
                index + 3,
                index + 4,
                index + 5,
                index + 6
            ]

            frames.append(
                Frame(
                    timestamp,
                    "100",
                    "Rx",
                    8,
                    False,
                    payload
                )
            )

            timestamp += 0.01

        return frames

    @staticmethod
    def generate_replay_sequence():

        return [

            0,
            1,
            2,
            3,
            4,
            5,

            2,
            3,
            4
        ]
