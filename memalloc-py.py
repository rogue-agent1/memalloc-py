#!/usr/bin/env python3
"""Memory allocator simulator — first fit, best fit, worst fit."""
import argparse
class MemAlloc:
    def __init__(s,size): s.memory=[("free",0,size)]
    def alloc(s,size,strategy="first"):
        candidates=[(i,b) for i,(t,start,sz) in enumerate(s.memory) if t=="free" and sz>=size]
        if not candidates: return None
        if strategy=="first": idx,block=candidates[0]
        elif strategy=="best": idx,block=min(candidates,key=lambda x:s.memory[x[0]][2])
        elif strategy=="worst": idx,block=max(candidates,key=lambda x:s.memory[x[0]][2])
        _,start,sz=s.memory[idx]
        s.memory[idx]=("alloc",start,size)
        if sz>size: s.memory.insert(idx+1,("free",start+size,sz-size))
        return start
    def free(s,addr):
        for i,(t,start,sz) in enumerate(s.memory):
            if t=="alloc" and start==addr: s.memory[i]=("free",start,sz);s._coalesce();return True
        return False
    def _coalesce(s):
        i=0
        while i<len(s.memory)-1:
            if s.memory[i][0]=="free" and s.memory[i+1][0]=="free":
                s.memory[i]=("free",s.memory[i][1],s.memory[i][2]+s.memory[i+1][2])
                s.memory.pop(i+1)
            else: i+=1
    def show(s):
        for t,start,sz in s.memory: print(f"  [{start:4d}-{start+sz-1:4d}] {t} ({sz})")
def main():
    p=argparse.ArgumentParser();p.add_argument("--size",type=int,default=1024);p.add_argument("--demo",action="store_true")
    a=p.parse_args()
    if a.demo:
        m=MemAlloc(a.size)
        a1=m.alloc(200);a2=m.alloc(300);a3=m.alloc(100)
        print("After alloc 200,300,100:");m.show()
        m.free(a2);print("\nAfter free 300:");m.show()
        a4=m.alloc(150);print("\nAfter alloc 150:");m.show()
if __name__=="__main__": main()
