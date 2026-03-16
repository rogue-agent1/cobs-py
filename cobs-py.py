#!/usr/bin/env python3
"""COBS (Consistent Overhead Byte Stuffing) encoding."""
import argparse
def encode(data):
    out=[];code=1;block=[]
    for b in data:
        if b==0:
            out.append(code);out.extend(block);code=1;block=[]
        else:
            block.append(b);code+=1
            if code==0xFF: out.append(code);out.extend(block);code=1;block=[]
    out.append(code);out.extend(block)
    return bytes(out)
def decode(data):
    out=[];i=0
    while i<len(data):
        code=data[i];i+=1
        for j in range(1,code):
            if i>=len(data): break
            out.append(data[i]);i+=1
        if code<0xFF and i<len(data): out.append(0)
    if out and out[-1]==0: out.pop()
    return bytes(out)
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("encode");a.add_argument("hex")
    a=sub.add_parser("decode");a.add_argument("hex")
    args=p.parse_args()
    if args.cmd=="encode": print(encode(bytes.fromhex(args.hex)).hex())
    elif args.cmd=="decode": print(decode(bytes.fromhex(args.hex)).hex())
if __name__=="__main__": main()
