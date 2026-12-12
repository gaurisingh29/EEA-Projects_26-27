//3 bit signed subtractor using 2's complement
module subtr(A, B, C);
 //declaring two signed inputs
 input signed [2:0] A; //[2:0] means three bits numbered as 2,1,0
 input signed [2:0] B;
 
 //declaring signed output
 output signed [2:0] C;

//subtraction
// A-B is written as A+(~B+1) ~ flips every bit of B, so 1+~B gives 2's complement of B
assign C=A+ (~B+3'b001); //3'b001 is 3-bit binary repr. of 1

endmodule

//ecplanation:
//.v is the circuit design and _tb.v is the testing of the circuit
//iverilog compiles the code 
//.vvp is the compiled simulation program, it is executed by vvp
//the terminal outputs the results (print) and gtkwave visualizes
// when we write iverilog -o subtractor.vvp subtractor.v subtractor_tb.v
// -o specifies the output filename  subtractor.vvp
//the other two are source files
//$dumpfile specifies the VCD filename.
// $dumpvars specifies the signals to record.