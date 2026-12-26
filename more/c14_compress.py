#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

def rle_encode(data: str) -> list[tuple[str, int]]:
    if not data:
        return []
    res, prev, count = [], data[0], 1
    for ch in data[1:]:
        if ch == prev:
            count += 1
        else:
            res.append((prev, count))
            prev, count = ch, 1
    res.append((prev, count))
    return res

def rle_decode(pairs: list[tuple[str, int]]) -> str:
    return "".join(ch * count for ch, count in pairs)

def lzw_encode(text: str) -> list[int]:
    table = {chr(i): i for i in range(256)}
    next_code, w, out = 256, "", []
    for ch in text:
        wc = w + ch
        if wc in table:
            w = wc
        else:
            out.append(table[w])
            table[wc] = next_code
            next_code += 1
            w = ch
    if w:
        out.append(table[w])
    return out

def lzw_decode(codes: list[int]) -> str:
    if not codes:
        return ""
    table = {i: chr(i) for i in range(256)}
    next_code = 256
    w = table[codes[0]]
    out = [w]
    for k in codes[1:]:
        entry = table[k] if k in table else w + w[0]
        out.append(entry)
        table[next_code] = w + entry[0]
        next_code += 1
        w = entry
    return "".join(out)

def main():
    sample = "AAAAABBBCCCCCCDD"
    enc_rle = rle_encode(sample)
    print("RLE:", sample, "->", enc_rle)
    assert rle_decode(enc_rle) == sample

    text = "TOBEORNOTTOBEORTOBEORNOT"
    enc_lzw = lzw_encode(text)
    print("LZW:", len(text), "chars ->", len(enc_lzw), "codes:", enc_lzw)
    assert lzw_decode(enc_lzw) == text

    # Special LZW case (KwKwK)
    assert lzw_decode(lzw_encode("ABABABA")) == "ABABABA"

if __name__ == "__main__":
    main()
