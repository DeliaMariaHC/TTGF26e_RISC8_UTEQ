
`timescale 1ns/1ps

// ============================================================
// Project: UTEQ-RISC8
// Version: 1.0
// Technology: GF180MCU - Tiny Tapeout TTGF26e
// File: tb.v
// Description: RTL and Gate Level Simulation Testbench
//
// Developed by:
//   Delia Hurtado
//   Ruben Velazquez
//
// Universidad Tecnológica de Querétaro (UTEQ)
// Mexico, 2026
// ============================================================

module tb;

    reg clk = 0;
    reg rst_n = 0;
    reg ena = 1;

    reg [7:0] ui_in = 0;
    reg [7:0] uio_in = 0;

    wire [7:0] uo_out;
    wire [7:0] uio_out;
    wire [7:0] uio_oe;

    // Power supply nets for gate-level simulation
`ifdef GL_TEST
    supply1 VPWR;
    supply0 VGND;
`endif

    // Simulation waveform
    initial begin
        $dumpfile("tb.fst");
        $dumpvars(0, tb);
    end

    // Device under test
    tt_um_uteq_risc8 dut (

`ifdef GL_TEST
        .VPWR(VPWR),
        .VGND(VGND),
`endif

        .clk(clk),
        .rst_n(rst_n),
        .ena(ena),
        .ui_in(ui_in),
        .uo_out(uo_out),
        .uio_in(uio_in),
        .uio_out(uio_out),
        .uio_oe(uio_oe)

    );

endmodule
