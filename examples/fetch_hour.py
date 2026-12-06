"""Download one hourly ORBITAAL snapshot from the published Zenodo archive."""

import hashlib
import io
import os
from pathlib import Path
import tarfile
from tempfile import NamedTemporaryFile
from urllib.request import Request, urlopen


ARCHIVE = "https://zenodo.org/api/records/12581515/files/orbitaal-snapshot-hour.tar.gz/content"
MEMBER = "SNAPSHOT/EDGES/hour/orbitaal-snapshot-date-2017-09-23-06-file-id-075606.snappy.parquet"
SHA256 = "ed43581dace43cc6d128df22a87b4fdce295e0e2dadba04b7e531ec8aa279fcd"


def main():
    target = Path(__file__).resolve().parents[1] / "data" / MEMBER
    if target.exists():
        if hashlib.sha256(target.read_bytes()).hexdigest() != SHA256:
            raise SystemExit(f"A different file already exists at {target}")
        print(f"Snapshot already available: {target.name}")
        return

    # This member is at the start of the fixed archive version. Bound the read
    # even if a server ignores the Range request and sends the whole archive.
    prefix_size = 2 * 1024 * 1024
    request = Request(ARCHIVE, headers={"Range": f"bytes=0-{prefix_size - 1}"})
    with urlopen(request, timeout=60) as response:
        prefix = response.read(prefix_size)
    with tarfile.open(fileobj=io.BytesIO(prefix), mode="r|gz") as archive:
        for item in archive:
            if item.name == MEMBER and item.isfile() and item.size == 324514:
                data = archive.extractfile(item).read()
                break
        else:
            raise SystemExit("The expected snapshot was absent from the archive prefix.")
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise SystemExit("Snapshot checksum mismatch.")
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, delete=False) as output:
        temporary = Path(output.name)
    try:
        temporary.write_bytes(data)
        try:
            os.link(temporary, target)
        except FileExistsError:
            if hashlib.sha256(target.read_bytes()).hexdigest() != SHA256:
                raise SystemExit(f"A different file already exists at {target}")
    finally:
        temporary.unlink()
    print(f"Ready: {target.name}")


if __name__ == "__main__":
    main()
