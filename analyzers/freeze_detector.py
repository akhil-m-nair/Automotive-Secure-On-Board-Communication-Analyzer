class FreezeDetector(object):

    @staticmethod
    def analyze(sequence):

        if not sequence:
            return None

        previous = sequence[0]

        freeze_value = None
        start_index = None
        repeat_count = 1

        for i in range(1, len(sequence)):

            current = sequence[i]

            if current == previous:

                if freeze_value is None:

                    freeze_value = current
                    start_index = i - 1
                    repeat_count = 2

                else:

                    repeat_count += 1

            else:

                if freeze_value is not None:

                    return {
                        "counter": freeze_value,
                        "start_index": start_index,
                        "repeat_count": repeat_count
                    }

            previous = current

        if freeze_value is not None:

            return {
                "counter": freeze_value,
                "start_index": start_index,
                "repeat_count": repeat_count
            }

        return None
