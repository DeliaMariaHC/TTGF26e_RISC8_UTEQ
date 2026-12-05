"""Two-pass assembler; decimal or 0x literals, labels, semicolon comments."""
import sys
from pathlib import Path
OPS='NOP LDI MOV ADD SUB AND OR XOR NOT SHL SHR JMP JZ IN OUT HALT'.split()
def assemble(text):
    labels={}; rows=[]; pc=0
    for line in text.splitlines():
        line=line.split(';')[0].strip().upper()
        if ':' in line:
            label,line=line.split(':',1); label=label.strip()
            if label in labels: raise ValueError('Duplicate label '+label)
            labels[label]=pc
        t=line.replace(',',' ').split()
        if not t: continue
        op=OPS.index(t[0]); rows.append((op,t[1:])); pc+=2 if op in (1,11,12) else 1
    if pc>256: raise ValueError('Program exceeds 256 bytes')
    def reg(x):
        if x not in ('R0','R1','R2','R3'): raise ValueError('Invalid register '+x)
        return int(x[1])
    def val(x):
        v=labels[x] if x in labels else int(x,0)
        if not 0<=v<=255: raise ValueError('Byte out of range')
        return v
    out=bytearray()
    for op,args in rows:
        n=0 if op in (0,15) else 2 if op in range(1,8) else 1
        if len(args)!=n: raise ValueError('Wrong operand count for '+OPS[op])
        code=op<<4
        if op in (11,12): out.extend((code,val(args[0]))); continue
        if n: code|=reg(args[0])<<2
        if 2<=op<=7: code|=reg(args[1])
        out.append(code)
        if op==1: out.append(val(args[1]))
    return bytes(out)
if __name__=='__main__':
    Path(sys.argv[2]).write_bytes(assemble(Path(sys.argv[1]).read_text()))
