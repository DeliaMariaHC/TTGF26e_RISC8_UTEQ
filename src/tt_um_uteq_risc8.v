`default_nettype none
module tt_um_uteq_risc8(input wire [7:0] ui_in, output wire [7:0] uo_out,
 input wire [7:0] uio_in, output wire [7:0] uio_out, output wire [7:0] uio_oe,
 input wire ena, clk, rst_n);
 reg [7:0] pc, ir, port_data;
 reg [7:0] r [0:3];
 reg z,c, drive;
 reg [2:0] state;
 localparam FETCH=0, EXEC=1, IMM=2, READIO=3, STOP=4;
 wire [3:0] op=ir[7:4];
 wire [1:0] d=ir[3:2], s=ir[1:0];
 wire [7:0] a=r[d], b=r[s];
 reg [8:0] alu;
 always @* begin
   alu=9'b0;
   case(op)
    3: alu={1'b0,a}+{1'b0,b};
    4: alu={1'b0,a}-{1'b0,b};
    5: alu={1'b0,a&b};
    6: alu={1'b0,a|b};
    7: alu={1'b0,a^b};
    8: alu={1'b0,~a};
    9: alu={a,1'b0};
    10: alu={a[0],1'b0,a[7:1]};
    default: alu=0;
   endcase
 end
 assign uo_out=pc;
 assign uio_out=port_data;
 assign uio_oe=(ena && rst_n && drive)?8'hff:8'h00;
 integer i;
 always @(posedge clk) begin
  if(!rst_n) begin
   pc<=0; ir<=0; port_data<=0; z<=0; c<=0; drive<=0; state<=FETCH;
   for(i=0;i<4;i=i+1) r[i]<=0;
  end else if(ena) begin
   case(state)
    FETCH: begin ir<=ui_in; pc<=pc+1'b1; state<=EXEC; end
    EXEC: begin
     state<=FETCH;
     case(op)
      0: ;
      1,11,12: state<=IMM;
      2: r[d]<=b;
      3,4,5,6,7,8,9,10: begin r[d]<=alu[7:0]; z<=alu[7:0]==0; c<=alu[8]; end
      13: begin drive<=0; state<=READIO; end
      14: begin port_data<=r[d]; drive<=1; end
      15: state<=STOP;
      default: state<=STOP;
     endcase
    end
    IMM: begin
     pc<=pc+1'b1; state<=FETCH;
     if(op==1) r[d]<=ui_in;
     else if(op==11 || (op==12 && z)) pc<=ui_in;
    end
    READIO: begin r[d]<=uio_in; state<=FETCH; end
    STOP: state<=STOP;
    default: state<=STOP;
   endcase
  end
 end
 wire _unused=&{c,1'b0};
endmodule
`default_nettype wire
