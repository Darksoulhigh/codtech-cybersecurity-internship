#!/usr/bin/env python3

import argparse, sys
from cryptography.fernet import Fernet

def gen_key(path: str):
    key = Fernet.generate_key()
    with open(path, "wb") as f:
        f.write(key)
    print(f"[OK] Key saved to {path}")

def load_key(path: str) -> Fernet:
    with open(path, "rb") as f:
        key = f.read()
    return Fernet(key)

def encrypt(keyfile: str, infile: str, outfile: str):
    f = load_key(keyfile)
    with open(infile, "rb") as src:
        data = src.read()
    enc = f.encrypt(data)
    with open(outfile, "wb") as dst:
        dst.write(enc)
    print(f"[OK] Encrypted -> {outfile}")

def decrypt(keyfile: str, infile: str, outfile: str):
    f = load_key(keyfile)
    with open(infile, "rb") as src:
        data = src.read()
    dec = f.decrypt(data)
    with open(outfile, "wb") as dst:
        dst.write(dec)
    print(f"[OK] Decrypted -> {outfile}")

def main():
    ap = argparse.ArgumentParser(description="AES-256 file encryption/decryption (Fernet)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_key = sub.add_parser("genkey", help="Generate and store a new key")
    p_key.add_argument("--keyfile", required=True)

    p_enc = sub.add_parser("enc", help="Encrypt a file")
    p_enc.add_argument("--keyfile", required=True)
    p_enc.add_argument("--infile", required=True)
    p_enc.add_argument("--outfile", required=True)

    p_dec = sub.add_parser("dec", help="Decrypt a file")
    p_dec.add_argument("--keyfile", required=True)
    p_dec.add_argument("--infile", required=True)
    p_dec.add_argument("--outfile", required=True)

    args = ap.parse_args()
    if args.cmd == "genkey":
        gen_key(args.keyfile)
    elif args.cmd == "enc":
        encrypt(args.keyfile, args.infile, args.outfile)
    elif args.cmd == "dec":
        decrypt(args.keyfile, args.infile, args.outfile)

if __name__ == "__main__":
    main()
