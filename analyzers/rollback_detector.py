class RollbackDetector(object):

    @staticmethod
    def analyze(sequence):

        for i in range(1, len(sequence)):

            previous = sequence[i - 1]
            current = sequence[i]

            if current < previous:

                return {
                    "previous_counter": previous,
                    "current_counter": current,
                    "index": i,
                    "rollback_amount": previous - current
                }

        return None
