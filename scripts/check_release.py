"""Offline publication checks. No network requests and no files written."""
import argparse
import importlib.util
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def prose(text):
    return re.sub(r'```.*?```', '', text, flags=re.S)


def anchors(text):
    result = set(re.findall(r'<a\s+[^>]*id=[\"\']([^\"\']+)', text))
    counts = {}
    for title in re.findall(r'^#{1,6}\s+(.+)$', prose(text), flags=re.M):
        title = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', title)
        slug = re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        result.add(slug + (f'-{count}' if count else ''))
    return result


def check_markdown(root):
    root = root.resolve()
    errors = []
    for path in sorted(root.rglob('*.md')):
        if any(p in {'.git', '__pycache__', '.venv', '.tmp'} for p in path.relative_to(root).parts):
            continue
        text = path.read_text(encoding='utf-8')
        label = path.relative_to(root).as_posix()
        if re.search(r'\b[A-Za-z]:\\(?:Users|01-cmcc)\\|file://|https?://(?:localhost|127\.0\.0\.1)(?:[:/]|$)', text, re.I):
            errors.append(f'{label}: machine/private location in public Markdown')
        for destination in re.findall(r'\]\(([^)]+)\)', prose(text)):
            destination = destination.strip('<>')
            parts = urlsplit(destination)
            if parts.scheme or parts.netloc:
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if not target.is_relative_to(root):
                errors.append(f'{label}: link escapes publication root: {destination}')
            elif not target.is_file():
                errors.append(f'{label}: missing link: {destination}')
            elif parts.fragment and target.suffix == '.md':
                if unquote(parts.fragment) not in anchors(target.read_text(encoding='utf-8')):
                    errors.append(f'{label}: missing anchor: {destination}')
    return errors


def load_builder():
    spec = importlib.util.spec_from_file_location('release_builder', Path(__file__).with_name('build.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_catalog(root):
    builder = load_builder()
    entries, taxonomy = builder.validator.load(root)
    outputs = builder.publication(root)
    errors = []
    for path in (root / 'guide').rglob('*'):
        if path.is_file() and path.relative_to(root).as_posix() not in outputs:
            errors.append(f'Unexpected file in Pages directory: {path.name}')
    for name, content in outputs.items():
        path = root / name
        if not path.is_file() or path.read_bytes() != content.encode('utf-8'):
            errors.append(f'Generated file missing or stale: {name}')
    for lang, home in (('en', 'README.md'), ('zh-CN', 'README.zh-CN.md')):
        text = outputs[home]
        for entry in entries:
            if entry['url'] not in text:
                errors.append(f'{home}: resource not discoverable: {entry["id"]}')
            page = outputs[f'docs/{lang}/{entry["stage"]}.md']
            if entry['url'] not in page:
                errors.append(f'{lang}: resource missing from category: {entry["id"]}')
    for required in ('LICENSE', 'CONTRIBUTING.md', 'CONTRIBUTING.zh-CN.md', 'data/guide/map.json', 'guide/index.html',
                     '.github/workflows/ci.yml', 'docs/en/curation.md', 'docs/zh-CN/curation.md'):
        if not (root / required).is_file():
            errors.append(f'Missing publication file: {required}')
    return errors, len(entries), len(taxonomy['stages'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        errors = check_markdown(args.root)
        catalog_errors, count, stages = check_catalog(args.root)
        errors += catalog_errors
    except (OSError, ValueError) as exc:
        print(str(exc))
        return 1
    if errors:
        print('\n'.join(errors))
        return 1
    print(f'Publication checks passed: {count} resources, {stages} categories, bilingual navigation and generated files current.')
    print('Offline checks do not verify external availability, scientific claims, or all possible secrets.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
