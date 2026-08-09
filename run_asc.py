#!/usr/bin/env python3

from parsers.asc_parser import AscParser


def main():

    parser = AscParser(
        "test_data/freeze.asc"
    )

    frames = parser.parse()

    print("")
    print("PARSED FRAMES : %d" % len(frames))

    print("")

    for frame in frames:

        print(
            "timestamp=%s can_id=%s payload=%s"
            % (
                frame.timestamp,
                frame.can_id,
                frame.raw_payload
            )
        )


if __name__ == "__main__":
    main()
