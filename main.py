import os
from operator import itemgetter
from struct import pack


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    fd = os.open(os.path.join(in_dir, name), os.O_RDONLY)
    size = os.fstat(fd).st_size
    data = os.read(fd, size)
    while len(data) < size:
        data += os.read(fd, size - len(data))
    os.close(fd)
    line = data[:-1]
    if len(line) <= 512:
        parts = []
        i = 0
        end = len(line)
        while i < end:
            j = i + 1
            while j < end and 48 <= line[j] <= 57:
                j += 1
            parts.append(bytes([line[i]]) * int(line[i + 1:j]))
            i = j
    else:
        to_fmt = bytes.maketrans(
            b"abcdefghijklmnopqrstuvwxyz", b"s" * 26)
        to_idx = bytes.maketrans(
            b"abcdefghijklmnopqrstuvwxyz", bytes(range(26)))
        runs = tuple(bytes([c]) * 20000 for c in range(97, 123))
        big_runs = None
        parts = []
        start = 0
        total = len(line)
        while start < total:
            stop = start + 16384
            if stop >= total:
                stop = total
            else:
                while 48 <= line[stop] <= 57:
                    stop += 1
            seg = line[start:stop]
            fmt = seg.translate(to_fmt)
            fmt = fmt[1:] + fmt[:1]
            letters = seg.translate(to_idx, b"0123456789")
            out = pack(fmt, *itemgetter(*letters)(runs))
            if b"\x00" in out:
                if big_runs is None:
                    big_runs = tuple(
                        bytes([c]) * 1000000 for c in range(97, 123))
                out = pack(fmt, *itemgetter(*letters)(big_runs))
            parts.append(out)
            start = stop
    parts.append(b"\n")
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    fd = os.open(os.path.join(out_dir, out_name),
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    want = sum(len(p) for p in parts)
    wrote = os.writev(fd, parts)
    if wrote < want:
        rest = b"".join(parts)[wrote:]
        while rest:
            rest = rest[os.write(fd, rest):]
    os.close(fd)


main()
