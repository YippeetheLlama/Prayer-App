import argparse

def main():
    parser = argparse.ArgumentParser(
        prog="prayer",
        description="Prayer Manager"
    )

    subparser = parser.add_subparsers(dest="command")

    #Default Morning Prayer Time
    subparser.add_parser("run", help="Begin morning prayer time")

    #Prayer Management Menu
    subparser.add_parser("manage", help="Open the prayer managament menu")

    args = parser.parse_args()

    if args.command == "manage":
        pass #Run Management menu
    else:
        pass #Begin Morning Prayer routine