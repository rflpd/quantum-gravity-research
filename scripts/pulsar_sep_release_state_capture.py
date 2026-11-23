"""Read-only extraction of analysis/export source for provenance review."""
import json
import tarfile
from pulsar_sep_stage import ROOT, digest

OUT = ROOT / 'data/derived/pulsar-sep-release-state-v1'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve source audit')
    archive = ROOT / 'data/raw/pulsar-sep-analysis-v1/Analysis.tar.bz2'
    sha = digest(archive)
    if sha != '4739767d646d2e8f6d424241a467e35769b949ab1ae44a267b91ed857f24edb7':
        raise ValueError('Analysis source changed')
    OUT.mkdir()
    records = []
    with tarfile.open(archive) as source:
        for member in source:
            if not member.name.endswith('.py'):
                continue
            if not member.isfile() or member.size > 100000:
                raise ValueError('Unexpected analysis source')
            path = OUT / ('source-%02d.txt' % len(records))
            with path.open('xb') as stream:
                stream.write(source.extractfile(member).read())
            records.append(dict(member=member.name, local=path.name, sha256=digest(path)))
    with (OUT / 'source-receipt.json').open('x') as stream:
        json.dump(dict(archive_sha256=sha, files=records, author_code_executed=False), stream, indent=2)
        stream.write('\n')
    print(json.dumps(records, indent=2))


if __name__ == '__main__':
    main()
