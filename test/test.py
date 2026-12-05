import cocotb
from cocotb.triggers import Timer
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from assembler import assemble
async def tick(d,mem):
    d.clk.value=0
    await Timer(100,units='ns')
    d.ui_in.value=mem[int(d.uo_out.value)]
    await Timer(100,units='ns')
    d.clk.value=1
    await Timer(200,units='ns')
@cocotb.test()
async def instructions(d):
    cases=[('LDI R0,25\nLDI R1,15\nADD R0,R1\nOUT R0\nHALT',40),('LDI R0,0\nLDI R1,1\nSUB R0,R1\nOUT R0\nHALT',255),('LDI R0,170\nLDI R1,15\nAND R0,R1\nOR R0,R1\nXOR R0,R1\nNOT R0\nSHL R0\nSHR R0\nMOV R2,R0\nOUT R2\nHALT',127),('NOP\nLDI R0,1\nSUB R0,R0\nJZ YES\nLDI R0,99\nYES: JMP END\nLDI R0,88\nEND: OUT R0\nHALT',0),('IN R3\nOUT R3\nHALT',90)]
    for code,expected in cases:
        mem=assemble(code).ljust(256,b'\xf0')
        d.clk.value=0; d.ena.value=1; d.rst_n.value=0; d.uio_in.value=90
        await Timer(100,units='ns'); d.clk.value=1; await Timer(200,units='ns')
        assert int(d.uio_oe.value)==0
        d.rst_n.value=1
        for _ in range(80): await tick(d,mem)
        assert int(d.uio_out.value)==expected
        assert int(d.uio_oe.value)==255
        pc=int(d.uo_out.value)
        for _ in range(4): await tick(d,mem)
        assert int(d.uo_out.value)==pc
        d.ena.value=0; await Timer(100,units='ns'); assert int(d.uio_oe.value)==0
