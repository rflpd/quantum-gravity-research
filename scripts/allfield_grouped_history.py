"""Read-only closed-history audit; run before any further grouped resume."""
import fcntl
import hashlib
import json

from scripts import allfield_grouped_matrix as grouped

OUTPUT = grouped.ROOT/'data/derived/allfield-grouped-history-v1/checks.json'


def audit(directory):
    with (directory/'run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        pinned = json.loads((directory/'manifest.json').read_text())
        _, digests = grouped.read_groups(directory, pinned['groups'])
        prior, histories = {}, []
        for path in sorted((directory/'batches').glob('*.json')):
            batch = json.loads(path.read_text())
            before, after = batch['prefix_digests'], batch['group_digests']
            new = list(map(str, batch['new_ids']))
            if (len(before) != batch['groups_before'] or len(after) != batch['groups_after']
                    or len(set(new)) != len(new) or set(new) & set(before)
                    or set(after) != set(before) | set(new)):
                raise ValueError('Historical group coverage mismatch')
            if any(before.get(k) != v for k, v in prior.items()):
                raise ValueError('Historical prefix changed')
            if any(after.get(k) != v for k, v in before.items()):
                raise ValueError('Batch prefix changed')
            if any(digests.get(k) != v for k, v in after.items()):
                raise ValueError('Previously committed group missing or changed')
            count = pinned['baseline_count'] + sum(len(pinned['groups'][int(k)]['specs']) for k in after)
            if batch['entries'] != count:
                raise ValueError('Historical entry count mismatch')
            prior = after
            histories.append({'file': path.name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
        return {'histories': histories, 'group_digests': digests,
                'unjournaled_groups': sorted(set(digests)-set(prior)),
                'pending_files': sorted(p.name for p in directory.glob('.pending-*')),
                'manifest_sha256': hashlib.sha256((directory/'manifest.json').read_bytes()).hexdigest(),
                'pass': True}


def main():
    if OUTPUT.exists():
        raise FileExistsError(OUTPUT)
    result = audit(grouped.DIRECTORY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    grouped.atomic(OUTPUT, {'scope': 'Closed-history integrity only', 'audit': result,
                           'runner_sha256': hashlib.sha256((grouped.ROOT/'scripts/allfield_grouped_history.py').read_bytes()).hexdigest()})
    print(json.dumps({'pass': result['pass'], 'batches': len(result['histories']),
                      'groups': len(result['group_digests']), 'unjournaled': result['unjournaled_groups']}))


if __name__ == '__main__':
    main()
