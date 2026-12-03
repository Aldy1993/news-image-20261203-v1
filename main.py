# THE WORLD — Thursday 3 December 2026 (news-image-20261203 v1)
# Entrypoint: validates the front-page image held beside this script and
# copies it, byte for byte, to the output directory. No network, no
# randomness: the same input bytes always produce the same output bytes.
#
# The image lives next to this file, so the working directory never
# matters: the grader runs `python3 /bot/main.py` from its own cwd. The
# output directory is $MAKEFUN_OUTPUT_DIR when set, else /output (the
# grader's writable directory), else ./out.
import hashlib
import os
import struct
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def output_dir():
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return from_env
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        return os.path.join(os.getcwd(), "out")


def inspect_png(blob):
    """Walk every PNG chunk, verify each CRC, and return (w, h, chunks, idat)."""
    if len(blob) < 8 or blob[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file (bad signature)")
    pos = 8
    chunks = 0
    idat = 0
    width = height = 0
    saw_ihdr = saw_iend = False
    while pos + 8 <= len(blob):
        (length,) = struct.unpack(">I", blob[pos:pos + 4])
        ctype = blob[pos + 4:pos + 8].decode("ascii")
        data_start = pos + 8
        data_end = data_start + length
        crc_end = data_end + 4
        if crc_end > len(blob):
            raise SystemExit(f"chunk {ctype} overruns the end of the file")
        (stored,) = struct.unpack(">I", blob[data_end:crc_end])
        computed = zlib.crc32(blob[pos + 4:data_end]) & 0xFFFFFFFF
        if stored != computed:
            raise SystemExit(f"chunk {ctype} fails its CRC check")
        chunks += 1
        data = blob[data_start:data_end]
        if ctype == "IHDR":
            if saw_ihdr:
                raise SystemExit("two IHDR chunks")
            saw_ihdr = True
            width, height = struct.unpack(">II", data[:8])
            if (width, height) != (1024, 1024):
                raise SystemExit(f"IHDR is {width}x{height}, expected 1024x1024")
            if data[8] != 8 or data[9] != 2:
                raise SystemExit("expected 8-bit RGB colour type 2")
        if ctype == "IDAT":
            idat += length
        if ctype == "IEND":
            saw_iend = True
            if crc_end != len(blob):
                raise SystemExit("trailing bytes after IEND")
            break
        pos = crc_end
    if not saw_ihdr:
        raise SystemExit("no IHDR chunk found")
    if not saw_iend:
        raise SystemExit("no IEND chunk found")
    if idat == 0:
        raise SystemExit("no IDAT chunk found (image carries no pixel data)")
    return width, height, chunks, idat


def main():
    with open(SRC, "rb") as fh:
        blob = fh.read()
    if len(blob) > 1048576:
        raise SystemExit(f"entry.png is {len(blob)} bytes, over the 1 MiB cap")
    width, height, chunks, idat = inspect_png(blob)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    with open(out, "wb") as fh:
        fh.write(blob)
    with open(out, "rb") as fh:
        back = fh.read()
    if back != blob:
        raise SystemExit("read-back of the written output differs from entry.png")
    digest = hashlib.sha256(blob).hexdigest()
    print(
        f"{chunks} PNG chunks verified, {idat} image bytes, "
        f"{width}x{height}, {len(blob)} total bytes, sha256 {digest[:16]}… -> {out}"
    )


if __name__ == "__main__":
    main()
