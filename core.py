from __future__ import annotations
import json, hashlib, re

def obj(value, required, optional=()):
    if not isinstance(value,dict) or not required.issubset(value) or set(value)-set(required)-set(optional):
        raise ValueError("invalid object fields")

def label(value):
    if not isinstance(value,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}",value):
        raise ValueError("invalid identifier")
    return value

def labels(value):
    if not isinstance(value,list) or len(value)>10000: raise ValueError("invalid identifiers")
    result=[label(x) for x in value]
    if len(set(result))!=len(result): raise ValueError("duplicate identifier")
    return sorted(result)

def integer(value, lo, hi):
    if type(value) is not int or not lo<=value<=hi: raise ValueError("integer out of range")
    return value

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
import re
def evaluate(d):
    obj(d,{'inventory','scans'})
    def index(rows,scan):
        if not isinstance(rows,list) or len(rows)>10000: raise ValueError("invalid rows")
        result={}
        for r in rows:
            obj(r,{'id','revision','sha256'}|({'verified','decoded'} if scan else set()))
            ident=label(r['id']); rev=label(r['revision']); sha=r['sha256']
            if not isinstance(sha,str) or not re.fullmatch('[0-9a-f]{64}',sha): raise ValueError("invalid digest")
            if ident in result: raise ValueError("duplicate job identity")
            result[ident]=(rev,sha,r)
        return result
    a=index(d['inventory'],False); b=index(d['scans'],True)
    missing=sorted(set(a)-set(b)); extra=sorted(set(b)-set(a)); changed=[]; invalid=[]
    for ident in sorted(set(a)&set(b)):
        if a[ident][:2]!=b[ident][:2]: changed.append(ident)
        if b[ident][2]['verified'] is not True or b[ident][2]['decoded'] is not True: invalid.append(ident)
    return {'complete':not(missing or extra or changed or invalid),'missing':missing,'extra':extra,'changed':changed,'unverified':invalid}
