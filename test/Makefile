SIM ?= icarus
TOPLEVEL_LANG = verilog
TOPLEVEL = tb
MODULE = test
VERILOG_SOURCES = $(PWD)/tb.v $(PWD)/../src/tt_um_uteq_risc8.v
ifeq ($(GATES),yes)
VERILOG_SOURCES = $(PWD)/tb.v $(PWD)/gatelevel_netlist.v
COMPILE_ARGS += -DFUNCTIONAL -DSIM -DUSE_POWER_PINS
endif
include $(shell cocotb-config --makefiles)/Makefile.sim
