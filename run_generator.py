#!/usr/bin/env python3

from generators.test_data_generator import TestDataGenerator
from generators.asc_generator import AscGenerator
from analyzers.replay_detector import ReplayDetector

from analyzers.freeze_detector import FreezeDetector
from analyzers.rollback_detector import RollbackDetector


def main():

    print("")
    print("NORMAL")
    print(
        TestDataGenerator.generate_counter_sequence()
    )

    print("")
    print("FREEZE")
    print(
        TestDataGenerator.generate_freeze_sequence()
    )

    print("")
    print("ROLLBACK")
    print(
        TestDataGenerator.generate_rollback_sequence()
    )

    print("")
    print("DUPLICATE")
    print(
        TestDataGenerator.generate_duplicate_sequence()
    )

    print("")
    print("REPLAY")
    print(
        TestDataGenerator.generate_replay_sequence()
    )

    #
    # ASC Generation
    #

    normal_frames = (
        TestDataGenerator.generate_normal_frames()
    )

    AscGenerator.write(
        normal_frames,
        "test_data/normal.asc"
    )

    freeze_frames = (
        TestDataGenerator.generate_freeze_frames()
    )

    AscGenerator.write(
        freeze_frames,
        "test_data/freeze.asc"
    )

    rollback_frames = (
        TestDataGenerator.generate_rollback_frames()
    )

    AscGenerator.write(
        rollback_frames,
        "test_data/rollback.asc"
    )

    print("")
    print("Generated test_data/normal.asc")
    print("Generated test_data/freeze.asc")
    print("Generated test_data/rollback.asc")

    #
    # Freeze Detection Demo
    #

    freeze_seq = (
        TestDataGenerator.generate_freeze_sequence()
    )

    event = FreezeDetector.analyze(
        freeze_seq
    )

    if event:

        print("")
        print("FREEZE DETECTED")

        print(
            "counter      : %s" %
            event["counter"]
        )

        print(
            "start_index  : %s" %
            event["start_index"]
        )

        print(
            "repeat_count : %s" %
            event["repeat_count"]
        )

    #
    # Rollback Detection Demo
    #

    rollback_seq = (
        TestDataGenerator.generate_rollback_sequence()
    )

    event = RollbackDetector.analyze(
        rollback_seq
    )

    if event:

        print("")
        print("ROLLBACK DETECTED")

        print(
            "previous_counter : %s" %
            event["previous_counter"]
        )

        print(
            "current_counter  : %s" %
            event["current_counter"]
        )

        print(
            "index            : %s" %
            event["index"]
        )

        print(
            "rollback_amount  : %s" %
            event["rollback_amount"]
        )
    
    replay_seq = (
        TestDataGenerator.generate_replay_sequence()
    )

    event = ReplayDetector.analyze(
        replay_seq
    )

    if event:

        print("")
        print("REPLAY DETECTED")

        print(
            "counter : %s"
            % event["counter"]
        )

        print(
            "index   : %s"
            % event["index"]
        )

if __name__ == "__main__":
    main()

