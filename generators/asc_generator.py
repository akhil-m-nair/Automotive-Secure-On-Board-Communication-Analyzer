from datetime import datetime


class AscGenerator(object):

    @staticmethod
    def write(frames, filename):

        now = datetime.now()

        date_str = now.strftime(
            "%a %b %d %I:%M:%S.000 %p %Y"
        )

        with open(filename, "w") as asc_file:

            asc_file.write(
                "date %s\n" % date_str
            )

            asc_file.write(
                "base hex timestamps absolute\n"
            )

            asc_file.write(
                "internal events logged\n\n"
            )

            asc_file.write(
                "Begin Triggerblock %s\n" %
                date_str
            )

            asc_file.write(
                "  0.000000 Start of measurement\n"
            )

            for frame in frames:

                payload_str = " ".join(
                    "%02X" % byte
                    for byte in frame.raw_payload
                )

                asc_file.write(
                    "  %.6f 1 %-15s %-4s d %d %s\n"
                    % (
                        frame.timestamp,
                        frame.can_id,
                        frame.direction,
                        frame.dlc,
                        payload_str
                    )
                )

            asc_file.write("\n")
            asc_file.write(
                "End TriggerBlock\n"
            )
