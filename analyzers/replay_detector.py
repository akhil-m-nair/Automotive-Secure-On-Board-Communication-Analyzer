class ReplayDetector(object):

    @staticmethod
    def analyze(sequence):

        seen = set()

        for index, counter in enumerate(sequence):

            if counter in seen:

                return {
                    "counter": counter,
                    "index": index
                }

            seen.add(counter)

        return None
