#!/usr/bin/env python3

from re import search

def tokenizer(rawdata):
    tokens = rawdata.strip().split()
    print(tokens)

tokenizer(open('d5.test').read())
