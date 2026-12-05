class CPU:
    def __init__(self, program):
        self.mem=bytes(program).ljust(256,b'\xf0'); self.r=[0]*4; self.pc=0; self.z=False; self.c=False; self.out=0; self.drive=False; self.halt=False
    def step(self, gpio=0):
        if self.halt: return
        ins=self.mem[self.pc]; self.pc=(self.pc+1)&255
        op,d,s=ins>>4,(ins>>2)&3,ins&3; a,b=self.r[d],self.r[s]
        if op in (1,11,12):
            v=self.mem[self.pc]; self.pc=(self.pc+1)&255
            if op==1: self.r[d]=v
            elif op==11 or self.z: self.pc=v
        elif op==2: self.r[d]=b
        elif 3<=op<=10:
            v=[a+b,a-b,a&b,a|b,a^b,255^a,a<<1,(a>>1)|((a&1)<<8)][op-3]&511
            self.r[d]=v&255; self.z=(v&255)==0; self.c=bool(v&256)
        elif op==13: self.drive=False; self.r[d]=gpio&255
        elif op==14: self.out=a; self.drive=True
        elif op==15: self.halt=True
