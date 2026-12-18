#!/usr/bin/env python3
"""Install the portable website agent and skills into the current user's folders."""

import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load_plan(kit, home):
    manifest = json.loads((kit / 'manifest.json').read_text(encoding='utf-8'))
    if manifest.get('version') != 1 or not isinstance(manifest.get('files'), dict):
        raise ValueError('Ungültiges Paketmanifest')
    names = {'website-agent', 'website-start', 'website-build', 'website-check', 'website-deploy', 'website-handover'}
    required = {'agents/website.toml'} | {f'skills/{name}/SKILL.md' for name in names}
    if not required.issubset(manifest['files']):
        raise ValueError('Agent oder notwendige Skills fehlen im Manifest')
    plan = []
    for relative, expected_hash in sorted(manifest['files'].items()):
        rel = Path(relative)
        if rel.is_absolute() or '..' in rel.parts:
            raise ValueError('Unsicherer Quellpfad im Manifest')
        if relative == 'agents/website.toml':
            target = home / '.codex' / relative
        elif len(rel.parts) >= 3 and rel.parts[0] == 'skills' and rel.parts[1] in names:
            target = home / '.agents' / rel
        else:
            raise ValueError(f'Unerwarteter Paketpfad: {relative}')
        source = kit / rel
        # The installer copies real package files, never symlink targets.
        for part in [source, *source.parents]:
            if part == kit:
                break
            if part.is_symlink():
                raise ValueError(f'Symlink in der Quelle: {relative}')
        data = source.read_bytes()
        if digest(data) != expected_hash:
            raise ValueError(f'Paketdatei verändert oder beschädigt: {relative}')
        for part in [target, *target.parents]:
            if part == home:
                break
            if part.is_symlink():
                raise ValueError(f'Installationsziel ist ein Symlink: {part}')
        if target.exists() and not target.is_file():
            raise ValueError(f'Ziel ist keine Datei: {target}')
        plan.append((source, target, data))
    return plan


def write_atomic(target, data):
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.website-install-', dir=str(target.parent))
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
        os.chmod(temporary, 0o644)
        os.replace(temporary, target)
    finally:
        Path(temporary).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--home', type=Path, default=Path.home(), help='Benutzerordner; abweichenden Pfad nur für isolierte Tests verwenden')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--dry-run', action='store_true', help='Zielpfade anzeigen, ohne Dateien zu schreiben')
    mode.add_argument('--check', action='store_true', help='Vorhandene Installation mit diesem Paket vergleichen')
    parser.add_argument('--update', action='store_true', help='Abweichende vorhandene Dateien nach Sicherung aktualisieren')
    args = parser.parse_args()
    home = args.home.expanduser().resolve()
    kit = Path(__file__).resolve().parents[1] / 'website-agent-kit'
    try:
        plan = load_plan(kit, home)
        conflicts = [(source, target, data) for source, target, data in plan if target.exists() and target.read_bytes() != data]
        missing = [target for _, target, _ in plan if not target.exists()]
        if args.check:
            for target in missing:
                print(f'FEHLT: {target}')
            for _, target, _ in conflicts:
                print(f'ABWEICHEND: {target}')
            if missing or conflicts:
                return 1
            print(f'Alle {len(plan)} Paketdateien am Ziel vorhanden und unverändert.')
            print('Dateiprüfung erfolgreich; die Erkennung im jeweiligen Codex-Client separat kontrollieren.')
            return 0
        if args.dry_run:
            for _, target, _ in plan:
                print(target)
            print(f'Vorschau: {len(plan)} Dateien; {len(missing)} fehlen; {len(conflicts)} abweichende Dateien. Nichts geschrieben.')
            return 0
        if conflicts and not args.update:
            print('Installation nicht begonnen: Abweichende Dateien sind bereits vorhanden.', file=sys.stderr)
            for _, target, _ in conflicts:
                print(target, file=sys.stderr)
            print('Bei einer beabsichtigten Aktualisierung --update verwenden; vorhandene Dateien werden vorher gesichert.', file=sys.stderr)
            return 1
        if conflicts:
            stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
            backup = home / '.agents' / 'website-agent-backups' / stamp
            for _, target, _ in conflicts:
                copy = backup / target.relative_to(home)
                copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, copy)
            print(f'Sicherung: {backup}')
        installed = []
        try:
            for _, target, data in plan:
                previous = target.read_bytes() if target.exists() else None
                if previous == data:
                    continue
                write_atomic(target, data)
                installed.append((target, previous))
            for _, target, data in plan:
                if target.read_bytes() != data:
                    raise OSError(f'Verifikation fehlgeschlagen: {target}')
        except OSError:
            # Restore only files changed by this invocation.
            for target, previous in reversed(installed):
                if previous is None:
                    target.unlink(missing_ok=True)
                else:
                    write_atomic(target, previous)
            raise
        print('Eingerichtet: Agent website und sechs Skills (ein Einstieg und fünf Arbeitsphasen).')
        print(f'Agent: {home / ".codex/agents/website.toml"}')
        print(f'Skills: {home / ".agents/skills"}')
        print(f'{len(installed)} Dateien geschrieben; {len(plan)} Zieldateien geprüft.')
        print('Aufruf im Websiteprojekt: Nutze $website-agent für diesen Auftrag.')
        print('Native Agentenrolle bei unterstütztem Client: Beauftrage den Agenten website mit diesem Auftrag.')
        print('Ein vorhandenes Gespräch zeigt neue Rollen möglicherweise noch nicht an. Erkennung im Client prüfen; andernfalls SKILL.md direkt angeben.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Einrichtung fehlgeschlagen: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
