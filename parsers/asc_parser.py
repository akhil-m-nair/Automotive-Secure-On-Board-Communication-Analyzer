from models.frame import Frame


class AscParser(object):

    def __init__(self, file_path):

        self.file_path = file_path

    def parse(self):

        frames = []

        with open(self.file_path, "r") as fp:

            for line in fp:

                line = line.strip()

                if not line:
                    continue

                if line.startswith("date"):
                    continue

                if line.startswith("base"):
                    continue

                if line.startswith("internal"):
                    continue

                if line.startswith("Begin"):
                    continue

                if line.startswith("End"):
                    continue

                if "Start of measurement" in line:
                    continue

                parts = line.split()

                if len(parts) < 14:
                    continue

                timestamp = float(parts[0])

                channel = parts[1]

                can_id = parts[2]

                direction = parts[3]

                dlc = int(parts[5])

                payload = []

                for byte in parts[6:]:

                    payload.append(
                        int(byte, 16)
                    )

                frame = Frame(
                    timestamp,
                    can_id,
                    direction,
                    dlc,
                    False,
                    payload
                )

                frames.append(frame)

        return frames
