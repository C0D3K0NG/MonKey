"""Deploy the reviewed lab template. This command creates billable AWS resources."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', choices=['beginner', 'intermediate'], required=True)
    parser.add_argument('--region', required=True)
    parser.add_argument('--profile', default='lab')
    parser.add_argument('--email', required=True)
    parser.add_argument('--stack', default='monkey-security-lab')
    parser.add_argument('--create-detector', choices=['true', 'false'], default='false')
    parser.add_argument('--minimum-severity', choices=['1', '4', '7', '9'], default='4')
    parser.add_argument('--preview', action='store_true', help='Create a change set without executing it.')
    args = parser.parse_args()
    if args.stage == 'intermediate':
        subprocess.run([sys.executable, str(ROOT / 'scripts' / 'build.py')], check=True)
        template = ROOT / 'build' / 'intermediate.json'
    else:
        template = ROOT / 'infra' / 'beginner.json'
    command = ['aws', 'cloudformation', 'deploy', '--template-file', str(template),
               '--stack-name', args.stack, '--region', args.region, '--profile', args.profile,
               '--capabilities', 'CAPABILITY_IAM', '--no-fail-on-empty-changeset',
               '--parameter-overrides', f'NotificationEmail={args.email}',
               f'CreateDetector={args.create_detector}', f'MinimumSeverity={args.minimum_severity}',
               '--tags', 'Project=MonKey', 'Environment=Lab']
    if args.preview:
        command.append('--no-execute-changeset')
    subprocess.run(command, check=True)
    if not args.preview:
        subprocess.run(['aws', 'cloudformation', 'describe-stacks', '--stack-name', args.stack,
                        '--region', args.region, '--profile', args.profile, '--query',
                        'Stacks[0].Outputs', '--no-cli-pager'], check=True)

if __name__ == '__main__':
    main()
