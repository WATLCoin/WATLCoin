#!/usr/bin/env python3
"""Mine a Scrypt genesis block the way chainparams.cpp CreateGenesisBlock() builds it.

usage: genesis.py <unix-time> <nBits hex, e.g. 1e0ffff0> [timestamp text]
Prints nNonce, the block hash (SHA256d, what the node calls the genesis hash) and the merkle root.
"""
import hashlib, struct, sys
from multiprocessing import Pool, cpu_count

TEXT = "Wattlecoin 20 Dec 2026: merge-mined Scrypt, fair launch, no premine"
# Same output key as Dogecoin's genesis: the genesis coinbase can never be spent anyway.
PUBKEY = bytes.fromhex("040184710fa689ad5023690c80f3a49c8f13f8d45b8c857fbcbc8bc4a8e4d3eb4b10f4d4604fa08dce601aaf0f470216fe1b51850b4acf21b179c45070ac7b03a9")
REWARD = 88 * 100_000_000

def dsha(b): return hashlib.sha256(hashlib.sha256(b).digest()).digest()

def push(data):
    assert len(data) < 76
    return bytes([len(data)]) + data

def coinbase(text):
    script_sig = bytes.fromhex("04ffff001d") + bytes.fromhex("0104") + push(text.encode())
    tx = struct.pack("<i", 1) + b"\x01" + b"\x00" * 32 + b"\xff\xff\xff\xff"
    tx += bytes([len(script_sig)]) + script_sig + b"\xff\xff\xff\xff"
    spk = push(PUBKEY) + b"\xac"
    tx += b"\x01" + struct.pack("<q", REWARD) + bytes([len(spk)]) + spk + struct.pack("<I", 0)
    return tx

def target(bits):
    exp, mant = bits >> 24, bits & 0xffffff
    return mant << (8 * (exp - 3))

def work(args):
    hdr76, tgt, start, step = args
    for nonce in range(start, 2**32, step):
        h = hdr76 + struct.pack("<I", nonce)
        if int.from_bytes(hashlib.scrypt(h, salt=h, n=1024, r=1, p=1, dklen=32), "little") <= tgt:
            return nonce
    return None

def main():
    ntime, bits = int(sys.argv[1]), int(sys.argv[2], 16)
    text = sys.argv[3] if len(sys.argv) > 3 else TEXT
    merkle = dsha(coinbase(text))
    hdr76 = struct.pack("<i", 1) + b"\x00" * 32 + merkle + struct.pack("<II", ntime, bits)
    tgt, n = target(bits), cpu_count()
    with Pool(n) as p:
        for nonce in p.imap_unordered(work, [(hdr76, tgt, i, n) for i in range(n)]):
            if nonce is not None:
                p.terminate()
                break
    h = hdr76 + struct.pack("<I", nonce)
    print(f"text   {text}")
    print(f"time   {ntime}\nbits   0x{bits:08x}\nnonce  {nonce}")
    print(f"hash   {dsha(h)[::-1].hex()}\nmerkle {merkle[::-1].hex()}")

if __name__ == "__main__":
    main()
