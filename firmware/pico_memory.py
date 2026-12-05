# MicroPython RP2040; external Pico only, verify voltage and isolate board drivers.
from machine import Pin
from time import sleep_us
addr=[Pin(i,Pin.IN) for i in range(8)]
data=[Pin(i+8,Pin.OUT,value=0) for i in range(8)]
clk=Pin(16,Pin.OUT,value=0); rst=Pin(17,Pin.OUT,value=0)
with open('program.bin','rb') as f: mem=f.read()
assert len(mem)<=256
mem=mem+b'\xf0'*(256-len(mem))
sleep_us(1000); clk.value(1); sleep_us(1000); clk.value(0); rst.value(1)
def step():
    clk.value(0); sleep_us(500)
    a=sum(p.value()<<i for i,p in enumerate(addr))
    for i,p in enumerate(data): p.value((mem[a]>>i)&1)
    sleep_us(500); clk.value(1); sleep_us(500); clk.value(0)
# Invoke step() in REPL or use a bounded loop. Each call is one clock cycle.
