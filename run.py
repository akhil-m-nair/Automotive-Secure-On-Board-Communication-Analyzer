#!/usr/bin/env python3

import argparse
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

from parsers.arxml_parser import ArxmlParser
from reporters.arxml_reporter import ArxmlReporter
from parsers.asc_parser import AscParser


def validate_input_file(filename, expected_extension):
    """
    Validate that the input file exists and has the expected extension.
    """

    path = Path(filename)

    if not path.exists():
        print(
            f"ERROR: Input file not found:\n"
            f"       {filename}"
        )
        sys.exit(1)

    if not path.is_file():
        print(
            f"ERROR: Input path is not a file:\n"
            f"       {filename}"
        )
        sys.exit(1)

    if path.suffix.lower() != expected_extension:
        print(
            f"ERROR: Invalid file type.\n"
            f"       Expected: {expected_extension}\n"
            f"       Received: {path.suffix or '<no extension>'}\n"
            f"       File:     {filename}"
        )
        sys.exit(1)

    return path


def run_arxml(args):

    input_file = validate_input_file(
        args.file,
        ".arxml"
    )

    arxml = ArxmlParser(str(input_file))

    try:
        arxml.parse()

    except ET.ParseError as error:
        print(
            "ERROR: Failed to parse ARXML file.\n"
            f"       File: {input_file}\n"
            f"       Reason: {error}"
        )
        sys.exit(1)

    except Exception as error:
        print(
            "ERROR: Failed to process ARXML file.\n"
            f"       File: {input_file}\n"
            f"       Reason: {error}"
        )
        sys.exit(1)

    if args.all:

        print("\n========== ARXML SUMMARY ==========")
        ArxmlReporter.print_summary(arxml)

        print("\n========== SECOC SUMMARY ==========")
        ArxmlReporter.print_secoc_summary(arxml)

        print("\n========== SECOC DATABASE ==========")
        ArxmlReporter.print_secoc_database(arxml)

    elif args.summary:

        print("\n========== ARXML SUMMARY ==========")
        ArxmlReporter.print_summary(arxml)

    elif args.secoc:

        print("\n========== SECOC SUMMARY ==========")
        ArxmlReporter.print_secoc_summary(arxml)

    elif args.secoc_detail:

        print("\n========== SECOC DATABASE ==========")
        ArxmlReporter.print_secoc_database(arxml)

    else:

        print("\n========== ARXML SUMMARY ==========")
        ArxmlReporter.print_summary(arxml)

        print("\n========== SECOC SUMMARY ==========")
        ArxmlReporter.print_secoc_summary(arxml)


def run_asc(args):

    input_file = validate_input_file(
        args.file,
        ".asc"
    )

    parser = AscParser(str(input_file))

    try:
        frames = parser.parse()

    except Exception as error:
        print(
            "ERROR: Failed to parse ASC file.\n"
            f"       File: {input_file}\n"
            f"       Reason: {error}"
        )
        sys.exit(1)

    print("")
    print("========== ASC SUMMARY ==========")
    print("")
    print("Frames Loaded: %d" % len(frames))

    for index, frame in enumerate(frames, start=1):

        print("")
        print("## Frame %d" % index)

        print(
            "Timestamp : %s"
            % frame.timestamp
        )

        print(
            "CAN ID    : %s"
            % frame.can_id
        )

        print(
            "Payload   : %s"
            % frame.raw_payload
        )


def main():

    cli = argparse.ArgumentParser(
        description="Automotive Secure Onboard Communication (SecOC) Security Analyzer"
    )

    subparsers = cli.add_subparsers(
        dest="command",
        required=True
    )

    # --------------------------------------------------
    # ARXML
    # --------------------------------------------------

    arxml_parser = subparsers.add_parser(
        "arxml",
        help="Analyze an AUTOSAR ARXML file"
    )

    arxml_parser.add_argument(
        "--file",
        required=True,
        help="Path to the ARXML file"
    )

    arxml_parser.add_argument(
        "--summary",
        action="store_true",
        help="Print ARXML summary"
    )

    arxml_parser.add_argument(
        "--secoc",
        action="store_true",
        help="Print SecOC summary"
    )

    arxml_parser.add_argument(
        "--secoc-detail",
        action="store_true",
        help="Print detailed SecOC database"
    )

    arxml_parser.add_argument(
        "--all",
        action="store_true",
        help="Print all ARXML and SecOC reports"
    )

    arxml_parser.set_defaults(func=run_arxml)

    # --------------------------------------------------
    # ASC
    # --------------------------------------------------

    asc_parser = subparsers.add_parser(
        "asc",
        help="Parse a Vector CANalyzer/CANoe ASC log"
    )

    asc_parser.add_argument(
        "--file",
        required=True,
        help="Path to the ASC file"
    )

    asc_parser.set_defaults(func=run_asc)

    args = cli.parse_args()

    args.func(args)


if __name__ == "__main__":
    main()