"""Offline catalog validation; URL syntax checks never perform network requests."""
import argparse
from datetime import date
import ipaddress
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')


def text(value):
    return isinstance(value, str) and bool(value.strip())


def bilingual(value):
    return isinstance(value, dict) and all(text(value.get(lang)) for lang in ('en', 'zh-CN'))


def valid_date(value):
    try:
        return isinstance(value, str) and date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def is_public_url(value):
    if not text(value) or re.search(r'[\s\\\x00-\x1f\x7f]', value):
        return False
    try:
        parts = urlsplit(value)
        host = parts.hostname
        if parts.scheme not in ('http', 'https') or not host or parts.username is not None or parts.password is not None:
            return False
        if parts.port is not None and not 1 <= parts.port <= 65535:
            return False
        host = host.rstrip('.').lower()
        try:
            address = ipaddress.ip_address(host)
            return address.is_global and not address.is_multicast
        except ValueError:
            pass
        labels = host.encode('idna').decode('ascii').split('.')
        if len(labels) < 2 or labels[-1] in {'localhost', 'local', 'internal', 'lan', 'home', 'corp', 'invalid', 'test'}:
            return False
        if not re.fullmatch(r'[a-z]{2,63}|xn--[a-z0-9-]+', labels[-1]):
            return False
        return all(re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', label) for label in labels)
    except (ValueError, UnicodeError):
        return False


def normalize_url(value):
    parts = urlsplit(value)
    host = (parts.hostname or '').lower()
    path = parts.path.rstrip('/')
    if host in ('arxiv.org', 'www.arxiv.org'):
        match = re.fullmatch(r'/(?:abs|pdf)/(.+?)(?:v\d+)?(?:\.pdf)?', path)
        if match:
            return 'https://arxiv.org/abs/' + match.group(1)
    if host == 'github.com':
        path = path.lower().removesuffix('.git')
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), path, parts.query, ''))


def validate(entries, taxonomy):
    errors = []
    if not isinstance(taxonomy, dict):
        return ['taxonomy must be an object']
    stages = taxonomy.get('stages')
    if not isinstance(stages, list) or not 6 <= len(stages) <= 8:
        return ['taxonomy needs 6–8 stages']
    ids = set()
    for stage in stages:
        if not isinstance(stage, dict):
            errors.append('stage must be an object')
            continue
        identifier = stage.get('id')
        if not isinstance(identifier, str) or not SLUG.fullmatch(identifier) or identifier in ids:
            errors.append('invalid or duplicate stage id')
        else:
            ids.add(identifier)
        if not bilingual(stage.get('name')) or not bilingual(stage.get('description')):
            errors.append('stage needs bilingual name and description')
    for key in ('types', 'modes', 'statuses'):
        values = taxonomy.get(key)
        if not isinstance(values, list) or not values or not all(text(v) for v in values) or len(set(values)) != len(values):
            errors.append('invalid taxonomy ' + key)
    if errors:
        return errors
    if not isinstance(entries, list) or not entries:
        return ['entries must be a nonempty array']
    seen_ids, seen_urls = set(), set()
    seen_featured = set()
    required = {'id', 'name', 'type', 'stage', 'url', 'summary', 'tags', 'mode', 'status', 'added', 'verification'}
    for index, entry in enumerate(entries):
        prefix = 'entry ' + str(index) + ': '
        if not isinstance(entry, dict):
            errors.append(prefix + 'must be an object')
            continue
        if not required.issubset(entry):
            errors.append(prefix + 'missing required fields')
        identifier = entry.get('id')
        if not isinstance(identifier, str) or not SLUG.fullmatch(identifier) or identifier in seen_ids:
            errors.append(prefix + 'invalid or duplicate id')
        else:
            seen_ids.add(identifier)
        if not text(entry.get('name')) or not bilingual(entry.get('summary')):
            errors.append(prefix + 'name and bilingual summary required')
        for key, allowed in (('stage', ids), ('type', taxonomy['types']), ('mode', taxonomy['modes']), ('status', taxonomy['statuses'])):
            if not isinstance(entry.get(key), str) or entry[key] not in allowed:
                errors.append(prefix + 'invalid ' + key)
        tags = entry.get('tags')
        if not isinstance(tags, list) or not tags or not all(isinstance(t, str) and SLUG.fullmatch(t) for t in tags):
            errors.append(prefix + 'invalid tags')
        elif len(set(tags)) != len(tags):
            errors.append(prefix + 'duplicate tags')
        if not valid_date(entry.get('added')):
            errors.append(prefix + 'invalid added date')
        url = entry.get('url')
        if not is_public_url(url):
            errors.append(prefix + 'URL must be public HTTP(S) syntax')
        else:
            normalized = normalize_url(url)
            if normalized in seen_urls:
                errors.append(prefix + 'duplicate resource URL')
            seen_urls.add(normalized)
        for key, low, high in (('year', 2000, date.today().year + 1),
                               ('featured', 1, 8), ('order', 0, 999)):
            if key in entry and (type(entry[key]) is not int or not low <= entry[key] <= high):
                errors.append(prefix + f'{key} must be an integer {low}..{high}')
        if type(entry.get('featured')) is int:
            if entry['featured'] in seen_featured:
                errors.append(prefix + 'duplicate featured position')
            seen_featured.add(entry['featured'])
        if 'blurb' in entry and not bilingual(entry['blurb']):
            errors.append(prefix + 'blurb must be bilingual')
        if 'links' in entry:
            links = entry['links']
            if not isinstance(links, dict) or any(k not in {'code', 'docs'} or not is_public_url(v) for k, v in links.items()):
                errors.append(prefix + 'links accepts only public code/docs URLs')
        if 'comparison' in entry:
            comparison = entry['comparison']
            if not isinstance(comparison, dict) or any(k not in {'target', 'feedback', 'timing', 'validation'} or not bilingual(v) for k, v in comparison.items()):
                errors.append(prefix + 'comparison accepts bilingual target/feedback/timing/validation')
        if 'comparison_source' in entry and not text(entry['comparison_source']):
            errors.append(prefix + 'comparison_source must be a nonempty locator string')
        verification = entry.get('verification')
        if not isinstance(verification, dict) or not valid_date(verification.get('checked')) or not is_public_url(verification.get('source_url')) or not text(verification.get('locator')):
            errors.append(prefix + 'verification needs checked date, public source_url, and locator')
        if isinstance(verification, dict) and 'note' in verification and not text(verification['note']):
            errors.append(prefix + 'verification.note must be a nonempty string')
    return errors


def load(root):
    return (json.loads((root / 'data/entries.json').read_text(encoding='utf-8')),
            json.loads((root / 'data/taxonomy.json').read_text(encoding='utf-8')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        errors = validate(*load(args.root))
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    if errors:
        print('\n'.join(errors))
        return 1
    print('Catalog valid (offline syntax and schema checks; no network verification).')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
