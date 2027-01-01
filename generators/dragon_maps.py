"""Extract six embedded maps from a WingMates dragon. Original code CC BY-NC 4.0."""
import argparse
import json
from pathlib import Path
import re
import struct

CREDIT = """WingMates dragon artwork | CC BY-NC 4.0
https://creativecommons.org/licenses/by-nc/4.0/
https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets/tree/main/dragon
Credit WingMates and indicate changes. Commercial use requires separate permission.
Source geometry, texture and motion inputs from Daniel Gruginski and Grab3D remain CC0.
"""


def extract(source, folder):
    data = source.read_bytes()
    magic, version, size, length, kind = struct.unpack_from("<4sIII4s", data)
    if (magic, version, size, kind) != (b"glTF", 2, len(data), b"JSON"):
        raise ValueError("Expected GLB 2.0")
    model = json.loads(data[20:20+length])
    n, tag = struct.unpack_from("<I4s", data, 20+length)
    binary = memoryview(data)[28+length:]
    if tag != b"BIN\0" or len(binary) != n:
        raise ValueError("Missing binary buffer")
    maps = {}
    for image in model.get("images", []):
        name = image["name"]
        if not re.fullmatch(r"(blue|golden|black)-(head|wing|hide)-(baseColor|normal)", name):
            raise ValueError("Unexpected map name")
        view = model["bufferViews"][image["bufferView"]]
        start, count = view.get("byteOffset", 0), view["byteLength"]
        if start < 0 or count < 4 or start + count > n or view["buffer"] != 0:
            raise ValueError("Invalid texture range")
        picture = binary[start:start+count]
        if image["mimeType"] != "image/jpeg" or picture[:2] != b"\xff\xd8":
            raise ValueError("Expected an embedded JPEG")
        maps[name] = picture
    if len(maps) != 6:
        raise ValueError("Use a Blue, Black or Golden Dragon GLB")
    folder.mkdir(exist_ok=False)
    (folder / "CREDIT.txt").write_text(CREDIT, encoding="utf8")
    for name, picture in maps.items():
        (folder / (name + ".jpg")).write_bytes(picture)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("new_folder", type=Path)
    args = parser.parse_args()
    extract(args.model, args.new_folder)
