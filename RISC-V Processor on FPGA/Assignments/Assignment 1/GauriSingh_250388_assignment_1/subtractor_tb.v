`timescale 1ns/1ps
module subtr_tb;
//inputs
reg signed[2:0] x;
reg signed [2:0] y; 
//output
wire signed [2:0] diff; //wire means to carry output from the circuit
subtr uut (x, y, diff); //unit under test

initial begin
    //file to store waveforms
    $dumpfile ("subtractor.vcd");
    $dumpvars (0, subtr_tb);
    //display the values
    $monitor ("x=%d, y=%d, difference=%d", x, y, diff);

        // Case 1: x> y
        x= 3;y= 1;
        #20; //waiting for 20 ns
        //Without it, all test cases would execute at the same simulation time

        // Case 2: x= y
        x= 2; y= 2;
        #20;

        // Case 3: x< y
        x= 1; y= 3;
        #20;

        // Case 4: Negative inputs
        x= -1; y= -3;
        #20;

        // Case 5: Positive and negative inputs
        x= -2; y= 1;
        #20;

        // End the simulation
        $finish; //stops the simulator

    end

endmodule
