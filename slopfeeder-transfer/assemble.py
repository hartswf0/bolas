"""Verify the four Slopfeeder prints before making them available for publication."""
import hashlib,json
from pathlib import Path
base=Path(__file__).resolve().parent
target=base.parent/'paeleo'/'slopfeeder'/'films'
target.mkdir(exist_ok=True,parents=True)
for item in json.loads((base/'manifest.json').read_text()):
    name=item['name']
    assert Path(name).name==name and name.endswith('.mp4')
    out=target/name
    assert not out.exists()
    hasher=hashlib.sha256()
    with out.open('xb') as stream:
        for index in item['parts']:
            part=(base/f'{index:03d}').read_bytes()
            stream.write(part)
            hasher.update(part)
    if out.stat().st_size!=item['bytes'] or hasher.hexdigest()!=item['sha256']:
        raise RuntimeError('Incorrect video bytes for '+name)
    print('Verified',name,out.stat().st_size,hasher.hexdigest(),flush=True)
