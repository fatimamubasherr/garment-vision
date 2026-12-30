"""Compare recorded predictions with class presence in the archived test split."""
import csv
import json
import sys
import zipfile
from pathlib import Path
from collections import Counter

def audit(report, archive):
    classes = ['Cut','Hole','Stain','ThreadError']
    records = {}
    with open(report, encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            name = Path(row['image']).stem
            record = records.setdefault(name, dict(status=row['status'], predictions=[]))
            if record['status'] != row['status']:
                raise ValueError(name)
            if row['defect']:
                record['predictions'].append([row['defect'],float(row['confidence'])])
    with zipfile.ZipFile(archive) as z:
        paths = {Path(p).stem:p for p in z.namelist() if '/test/labels/' in '/'+p and p.endswith('.txt') and not p.startswith('__MACOSX')}
        if set(records) != set(paths):
            raise ValueError("Report and test label filenames differ")
        for name, r in records.items():
            rows = z.read(paths[name]).decode().splitlines()
            r['labels'] = sorted({classes[int(row.split()[0])] for row in rows if row.strip()})
    return records

if __name__ == '__main__':
    records = audit(*sys.argv[1:])
    print(Counter((r['status'],bool(r['labels'])) for r in records.values()))
    for label in ['Cut','Hole','Stain','ThreadError']:
        print(label, Counter((label in r['labels'],any(d==label for d,_ in r['predictions'])) for r in records.values()))
    Path('audit.json').write_text(json.dumps(records,indent=2))
