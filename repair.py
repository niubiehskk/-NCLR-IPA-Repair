"""Repair only the observed truncated NCLR 2.0.1 IPA. Python 3.8+."""
import hashlib
import io
import struct
import sys
import zipfile
from pathlib import Path

SOURCE = "2ad8707d513652a15c657db54754f2cee1ac1a4030b1d52a4705a892f6e986f8"
RESULT = "f22d7acc52dd77336b5764f00d7221162287269874436b9123888cfce28fe6e7"


def repair(data):
    if hashlib.sha256(data).hexdigest() != SOURCE:
        raise ValueError("Different input. Do not apply this repair.")
    start = 92808870
    # The 283rd directory record lacks three zero bytes in its Unix extra field.
    directory = bytearray(data[start:] + bytes(3))
    pos = 0
    for index in range(370):
        header = struct.unpack_from("<4s5H3I2H", data, pos)
        name_len, extra_len = header[-2:]
        name = data[pos + 30:pos + 30 + name_len]
        if index >= 283:
            # Remaining entries are asset directories, PNGs and license files.
            mode = 0x41ED0010 if name.endswith(b"/") else 0x81A40000
            directory += struct.pack("<4sH5H3I5HII", b"PK\x01\x02", 798,
                                     *header[1:-1], 0, 0, 0, 0, mode, pos) + name
        pos += 30 + name_len + extra_len + header[7]
    end = struct.pack("<4s4H2IH", b"PK\x05\x06", 0, 0, 370, 370,
                      len(directory), start, 0)
    result = data[:start] + directory + end
    if not result.startswith(data) or hashlib.sha256(result).hexdigest() != RESULT:
        raise ValueError("Unexpected output")
    with zipfile.ZipFile(io.BytesIO(result)) as archive:
        if len(archive.infolist()) != 370 or archive.testzip() is not None:
            raise ValueError("ZIP check failed")
    return result


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 repair.py input.ipa output.ipa")
    fixed = repair(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2], "xb") as output:
        output.write(fixed)
    print("Verified 370 entries. SHA-256:", RESULT)
