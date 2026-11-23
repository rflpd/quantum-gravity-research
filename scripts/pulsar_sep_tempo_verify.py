#!/usr/bin/env python3
"""Verify the retained archive, allowing only pinned Git ident expansion."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import tarfile

from pulsar_sep_tempo_source import ROOT, RAW, OUT, COMMIT, CAP


def git_hash(blob):
    return hashlib.sha1(f'blob {len(blob)}\0'.encode() + blob).hexdigest()


def canonical(name, blob, expected):
    if len(blob) == expected['size'] and git_hash(blob) == expected['sha']:
        return blob, 0
    if not (name == 'tempo2.h' or name.endswith('.C')):
        raise ValueError('Mismatch outside ident paths: ' + name)
    token = ('$Id: ' + expected['sha'] + ' $').encode()
    count = blob.count(token)
    clean = blob.replace(token, b'$Id$')
    if not count or len(clean) != expected['size'] or git_hash(clean) != expected['sha']:
        raise ValueError('Unexplained content mismatch: ' + name)
    return clean, count


def verify():
    acquisition = json.loads((OUT/'acquisition.json').read_text())
    for record in acquisition['records']:
        blob = (ROOT/record['path']).read_bytes()
        if record['status'] != 'RECEIVED' or len(blob) != record['bytes'] or hashlib.sha256(blob).hexdigest() != record['sha256']:
            raise ValueError('Acquisition changed')
    tree = json.loads((RAW/'tree.json').read_text())
    if tree.get('truncated') or tree['sha'] != COMMIT:
        raise ValueError('Unexpected tree')
    # This API response echoes the requested commit, not the root tree object.
    root_entries = [e for e in tree['tree'] if '/' not in e['path']]
    root_entries.sort(key=lambda e: e['path'] + ('/' if e['type'] == 'tree' else ''))
    root_blob = b''.join(e['mode'].lstrip('0').encode() + b' ' + e['path'].encode()
                         + b'\0' + bytes.fromhex(e['sha']) for e in root_entries)
    root_sha = hashlib.sha1(f'tree {len(root_blob)}\0'.encode() + root_blob).hexdigest()
    if root_sha != '4c8d0a7febab5e965e59ae2e8cfcfe2a6e768df5':
        raise ValueError('Root tree identity mismatch')
    expected = {e['path']: e for e in tree['tree'] if e['type'] == 'blob'}
    members, total, attributes = {}, 0, None
    prefix = f'tempo2-{COMMIT}/'
    with tarfile.open(RAW/'source.tar.gz', 'r|gz') as archive:
        for member in archive:
            if member.isdir():
                continue
            if not member.name.startswith(prefix):
                raise ValueError('Unexpected root')
            name = member.name[len(prefix):]
            if name not in expected or name in members or '..' in PurePosixPath(name).parts:
                raise ValueError('Unexpected member')
            mode = expected[name]['mode']
            if member.issym() and mode == '120000':
                blob = member.linkname.encode()
            elif member.isfile() and mode in ('100644', '100755'):
                total += member.size
                if total > CAP or member.size > CAP:
                    raise ValueError('Expanded budget')
                blob = archive.extractfile(member).read()
            else:
                raise ValueError('Type mismatch')
            clean, count = canonical(name, blob, expected[name])
            if name.endswith('.gitattributes'):
                if name != '.gitattributes' or clean != b'tempo2.h ident\n*.C ident\n':
                    raise ValueError('Unexpected attributes')
                attributes = True
            members[name] = dict(bytes=len(blob), canonical_bytes=len(clean),
                                 archive_sha256=hashlib.sha256(blob).hexdigest(),
                                 git_blob_sha1=git_hash(clean), ident_expansions=count,
                                 mode=mode, symlink=member.issym())
    if set(members) != set(expected) or not attributes:
        raise ValueError('Incomplete archive/attributes')
    return dict(commit=COMMIT, tree_sha=root_sha, members=members,
                all_canonical_blob_contents_verified=True,
                original_byte_identity=False, extracted_or_executed=False,
                ident_files=sum(m['ident_expansions'] > 0 for m in members.values()),
                ident_expansions=sum(m['ident_expansions'] for m in members.values()),
                retained_source_bytes=sum(r['bytes'] for r in acquisition['records']),
                initial_failure='Raw archive Git hash mismatch at BTJmodel.C; ident expansion not accounted for',
                policy_reference='https://git-scm.com/docs/gitattributes#_ident',
                hashes={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in (Path(__file__), ROOT/'scripts/pulsar_sep_tempo_source.py',
                                  ROOT/'docs/pulsar_sep_build_scope_20260924.md', OUT/'acquisition.json')})


if __name__ == '__main__':
    result = verify()
    with (OUT/'checks-ident-v1.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('members', 'hashes')}, indent=2))
