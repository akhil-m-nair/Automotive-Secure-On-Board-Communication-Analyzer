#!/usr/bin/env python3

import argparse

from parsers.arxml_parser import ArxmlParser
from reporters.arxml_reporter import ArxmlReporter


def main():

    cli = argparse.ArgumentParser(
        description="ARXML Security Analyzer"
    )

    cli.add_argument(
        "--summary",
        action="store_true",
        help="Print ARXML summary"
    )

    cli.add_argument(
        "--secoc",
        action="store_true",
        help="Print SecOC PDUs summary"
    )

    cli.add_argument(
        "--secoc-detail",
        action="store_true",
        help="Print detailed SecOC PDUs database"
    )

    cli.add_argument(
        "--all",
        action="store_true",
        help="Print all reports"
    )

    args = cli.parse_args()

    arxml = ArxmlParser(
        "input/IMU_SDC_2021_Ecu_Extract_NotReleased_2018_33a.arxml"
    )

    arxml.parse()

    if args.all:

        ArxmlReporter.print_summary(arxml)
        ArxmlReporter.print_secoc_summary(arxml)
        ArxmlReporter.print_secoc_database(arxml)

    elif args.summary:

        ArxmlReporter.print_summary(arxml)

    elif args.secoc:

        ArxmlReporter.print_secoc_summary(arxml)

    elif args.secoc_detail:

        ArxmlReporter.print_secoc_database(arxml)

    else:

        ArxmlReporter.print_summary(arxml)
        ArxmlReporter.print_secoc_summary(arxml)


if __name__ == "__main__":
    main()
