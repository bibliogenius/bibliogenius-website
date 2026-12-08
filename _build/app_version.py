"""Builds app-version.json, the public file the app reads to tell its user
that a newer version is published (only when the user allowed the check).

The file is static and the same for everyone. Its shape:

    {"latest": "1.5.1",
     "min_supported": "1.3.0",
     "platforms": {"windows": {"latest": "1.5.0"}}}

`latest` comes from version.txt, which is bumped when the stores serve a
version, not when it is tagged. Everything else comes from the optional
overrides file, _build/app_versions.json:

    {"min_supported": "1.3.0",
     "platforms": {"windows": {"latest": "1.5.0"}}}

- `min_supported`: the oldest version still supported. An older app shows a
  notice that comes back at each launch (it is never blocked). Leave it out
  while no version has to be retired.
- `platforms.<name>` (ios, macos, android, windows, linux): replaces
  `latest` or `min_supported` for one platform, for the time a store lags
  behind the others. Remove the entry once the store has caught up.

The app refuses any value that is not a plain dotted version, so a mistake
here must fail the build rather than silently switch the notice off.
"""
import json
import os
import re

PLATFORMS = ('ios', 'macos', 'android', 'windows', 'linux')
OUTPUT_NAME = 'app-version.json'
OVERRIDES_NAME = 'app_versions.json'

_VERSION = re.compile(r'^\d{1,5}(\.\d{1,5}){0,3}$')
_FIELDS = ('latest', 'min_supported')


def _check_version(value, where):
    if not isinstance(value, str) or not _VERSION.match(value):
        raise ValueError(f'{where}: not a plain version: {value!r}')
    return value


def _as_tuple(version):
    return tuple(int(part) for part in version.split('.'))


def build_manifest(latest, overrides=None):
    """Return the manifest for the site version `latest` and the decoded
    overrides file (None when there is none). Raises ValueError on anything
    the app would refuse or that cannot be meant."""
    overrides = overrides or {}
    if not isinstance(overrides, dict):
        raise ValueError(f'{OVERRIDES_NAME}: expected an object')
    unknown = set(overrides) - {'min_supported', 'platforms'}
    if unknown:
        raise ValueError(f'{OVERRIDES_NAME}: unknown keys {sorted(unknown)}')

    manifest = {'latest': _check_version(latest, 'version.txt')}
    if 'min_supported' in overrides:
        manifest['min_supported'] = _check_version(
            overrides['min_supported'], 'min_supported')

    platforms = overrides.get('platforms', {})
    if not isinstance(platforms, dict):
        raise ValueError('platforms: expected an object')
    out = {}
    for name, entry in platforms.items():
        if name not in PLATFORMS:
            raise ValueError(f'platforms: unknown platform {name!r}')
        if not isinstance(entry, dict) or not entry:
            raise ValueError(f'platforms.{name}: expected a non-empty object')
        unknown = set(entry) - set(_FIELDS)
        if unknown:
            raise ValueError(f'platforms.{name}: unknown keys {sorted(unknown)}')
        out[name] = {
            field: _check_version(entry[field], f'platforms.{name}.{field}')
            for field in _FIELDS if field in entry
        }
    if out:
        manifest['platforms'] = out

    # A minimum above the latest version would tell every user of a platform
    # that the newest build is unsupported.
    for name in (None,) + tuple(out):
        own = out.get(name, {})
        effective_latest = own.get('latest', manifest['latest'])
        effective_min = own.get('min_supported', manifest.get('min_supported'))
        if effective_min and _as_tuple(effective_min) > _as_tuple(effective_latest):
            raise ValueError(
                f'{name or "default"}: min_supported {effective_min} is above '
                f'latest {effective_latest}')
    return manifest


def write_manifest(site_dir, build_dir, latest):
    """Write app-version.json at the site root. Returns its path, or None
    when the site has no version yet."""
    if not latest:
        return None
    overrides = None
    overrides_path = os.path.join(build_dir, OVERRIDES_NAME)
    if os.path.isfile(overrides_path):
        with open(overrides_path, encoding='utf-8') as f:
            overrides = json.load(f)
    manifest = build_manifest(latest, overrides)
    out = os.path.join(site_dir, OUTPUT_NAME)
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)
        f.write('\n')
    return out
