"""Read-only regional detector inventory using AWS CLI credentials."""
import argparse
import json
import subprocess

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--region', required=True)
    parser.add_argument('--profile', default='lab')
    args = parser.parse_args()
    base = ['aws', '--region', args.region, '--profile', args.profile, '--no-cli-pager']
    result = subprocess.run(base + ['guardduty', 'list-detectors', '--output', 'json'],
                            check=True, capture_output=True, text=True)
    ids = json.loads(result.stdout)['DetectorIds']
    if ids:
        print('Existing detector(s):', ', '.join(ids))
        print('Use --create-detector false (default). Do not create another detector.')
        for detector in ids:
            subprocess.run(base + ['guardduty', 'get-detector', '--detector-id', detector], check=True)
        print('Confirm Status is ENABLED; consult the owner if it is disabled or managed centrally.')
    else:
        print('No detector in this Region. Use --create-detector true if authorized to enable it.')

if __name__ == '__main__':
    main()
