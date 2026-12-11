"""Download only the official public installer and verify all of its bytes."""
import concurrent.futures
import hashlib
import json
import os
import pathlib
import re
import time
import urllib.request
import urllib.parse

manifest = json.loads(pathlib.Path('release.json').read_text())
version = manifest['version']
name = manifest['name']
size = manifest['bytes']
checksum = manifest['sha256']
assert re.fullmatch(r'\d+\.\d+\.\d+', version)
assert name == f'CZAI-Generic_{version}_x64-setup.exe'
assert isinstance(size, int) and size > 0
assert re.fullmatch(r'[a-f0-9]{64}', checksum)
url = f'https://www.changzhiai.com/czai-download/{name}'
event_file = os.environ.get('GITHUB_EVENT_PATH')
if event_file:
    candidate = json.loads(pathlib.Path(event_file).read_text()).get('inputs', {}).get('asset_url')
    if candidate:
        parsed = urllib.parse.urlparse(candidate)
        assert parsed.scheme == 'https' and parsed.hostname == 'release-assets.githubusercontent.com'
        url = candidate
        print('::add-mask::' + candidate, flush=True)
chunk_size = 16 * 1024 * 1024
parts = pathlib.Path('.download-parts')
parts.mkdir(exist_ok=True)

def download(index):
    start = index * chunk_size
    end = min(size - 1, start + chunk_size - 1)
    destination = parts / str(index)
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, headers={'Range': f'bytes={start}-{end}', 'User-Agent': 'CZAI-Public-Release'})
            with urllib.request.urlopen(request, timeout=120) as response:
                assert response.status == 206
                assert response.headers['Content-Range'] == f'bytes {start}-{end}/{size}'
                content = response.read()
            assert len(content) == end - start + 1
            destination.write_bytes(content)
            print(f'Part {index + 1} verified ({len(content)} bytes)', flush=True)
            return destination
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)

count = (size + chunk_size - 1) // chunk_size
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    files = list(pool.map(download, range(count)))
digest = hashlib.sha256()
with open(name, 'wb') as installer:
    for file in files:
        content = file.read_bytes()
        digest.update(content)
        installer.write(content)
        file.unlink()
assert pathlib.Path(name).stat().st_size == size
assert digest.hexdigest() == checksum, 'Installer checksum mismatch'
with open(name, 'rb') as installer:
    assert installer.read(2) == b'MZ', 'Invalid Windows installer'
pathlib.Path(name + '.sha256').write_text(f'{checksum}  {name}\n')
print(f'Installer verified: {checksum}', flush=True)
