"""Format a synthetic local event; never calls AWS."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from handler import normalize, format_alert

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('event', type=Path)
    args = parser.parse_args()
    subject, message = format_alert(normalize(json.loads(args.event.read_text(encoding='utf-8'))))
    print(subject)
    print(message)

if __name__ == '__main__':
    main()
