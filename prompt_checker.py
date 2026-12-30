import argparse
import json
import re
from pathlib import Path

TOKEN = re.compile(r'(?<!\{)\{\{([^{}]*)\}\}(?!\})')


def check_template(template, variables):
    required = set()
    invalid = []
    for match in TOKEN.finditer(template):
        name = match.group(1).strip()
        if name.isidentifier():
            required.add(name)
        else:
            invalid.append(match.group(0))

    remaining = TOKEN.sub('', template)
    if '{{' in remaining or '}}' in remaining:
        invalid.append('Unmatched or nested double braces')

    return {
        'missing': sorted(required - variables.keys()),
        'unused': sorted(variables.keys() - required),
        'invalid': invalid,
    }


def main():
    parser = argparse.ArgumentParser(description='Check prompt templates.')
    parser.add_argument('template', type=Path)
    parser.add_argument('variables', type=Path)
    args = parser.parse_args()
    try:
        template = args.template.read_text(encoding='utf-8')
        variables = json.loads(args.variables.read_text(encoding='utf-8'))
        if not isinstance(variables, dict):
            raise ValueError('Variables must be a JSON object.')
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    result = check_template(template, variables)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(bool(result['missing'] or result['invalid']))


if __name__ == '__main__':
    raise SystemExit(main())
