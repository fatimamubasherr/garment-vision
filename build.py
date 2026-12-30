import base64, json, sys, zipfile
from pathlib import Path
from audit import audit

records = audit(*sys.argv[1:])
classes = ['Cut','Hole','Stain','ThreadError']
rows = []
with zipfile.ZipFile(sys.argv[2]) as z:
    for name,r in records.items():
        boxes = [list(map(float,line.split())) for line in z.read('Fabric defect detection/test/labels/'+name+'.txt').decode().splitlines() if line.strip()]
        assert all(len(b)==5 for b in boxes)
        image = base64.b64encode(z.read('Fabric defect detection/test/images/'+name+'.jpg')).decode()
        rows.append(dict(name=name,boxes=boxes,image=image,**r))
root=Path(__file__).parent
(root/'docs').mkdir(exist_ok=True)
(root/'docs/index.html').write_text((root/'template.html').read_text().replace('DATASET_HERE',json.dumps(rows,separators=(',',':'))))
