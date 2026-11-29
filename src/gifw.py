#!/usr/bin/env python3
"""Scrittore GIF minimale: ogni fotogramma e' a schermo intero, nessun ritaglio, nessuna fusione di fotogrammi
identici, un'unica tavolozza globale. Pensato per app con decoder semplici."""
import struct


def lzw(data, mcs):
    clear = 1 << mcs
    eoi = clear + 1
    code_size = mcs + 1
    table = {}
    next_code = eoi + 1
    out = bytearray()
    acc = 0
    nacc = 0

    def emit(code, size):
        nonlocal acc, nacc
        acc |= code << nacc
        nacc += size
        while nacc >= 8:
            out.append(acc & 0xFF)
            acc >>= 8
            nacc -= 8

    emit(clear, code_size)
    prefix = data[0]
    for px in data[1:]:
        key = (prefix << 8) | px
        nxt = table.get(key)
        if nxt is not None:
            prefix = nxt
            continue
        emit(prefix, code_size)
        if next_code > (1 << code_size) - 1 and code_size < 12:
            code_size += 1
        if next_code < 4096:
            table[key] = next_code
            next_code += 1
        else:
            emit(clear, code_size)
            table = {}
            next_code = eoi + 1
            code_size = mcs + 1
        prefix = px
    emit(prefix, code_size)
    emit(eoi, code_size)
    if nacc:
        out.append(acc & 0xFF)
    return bytes(out)


def write_gif(path, frames, palette, size, delay_ms, loop=0):
    """frames: lista di liste di indici (riga per riga); palette: lista di (r,g,b)"""
    w, h = size
    n = 1
    while (1 << n) < len(palette):
        n += 1
    n = max(n, 2)
    pal = list(palette) + [(0, 0, 0)] * ((1 << n) - len(palette))
    out = bytearray(b'GIF89a')
    out += struct.pack('<HHBBB', w, h, 0x80 | 0x70 | (n - 1), 0, 0)
    for c in pal:
        out += bytes(c)
    out += b'\x21\xff\x0bNETSCAPE2.0\x03\x01' + struct.pack('<H', loop) + b'\x00'
    delays = delay_ms if isinstance(delay_ms, (list, tuple)) else [delay_ms] * len(frames)
    for fidx, dms in zip(frames, delays):
        delay_cs = max(2, int(round(dms / 10.0)))
        out += b'\x21\xf9\x04' + bytes([1 << 2]) + struct.pack('<H', delay_cs) + b'\x00\x00'
        out += b'\x2c' + struct.pack('<HHHHB', 0, 0, w, h, 0)
        out += bytes([n])
        data = lzw(fidx, n)
        for i in range(0, len(data), 255):
            blk = data[i:i + 255]
            out += bytes([len(blk)]) + blk
        out += b'\x00'
    out += b'\x3b'
    with open(path, 'wb') as fh:
        fh.write(out)
