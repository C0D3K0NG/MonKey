"""Inject the canonical handler into CloudFormation's inline Python code."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def build():
    template = json.loads((ROOT / 'infra' / 'intermediate.template.json').read_text(encoding='utf-8'))
    source = (ROOT / 'src' / 'handler.py').read_text(encoding='utf-8')
    template['Resources']['Processor']['Properties']['Code']['ZipFile'] = source
    target = ROOT / 'build' / 'intermediate.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(template, indent=2) + '\n', encoding='utf-8')
    print(target)
    return target

if __name__ == '__main__':
    build()
