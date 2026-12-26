`timescale 1ns/1ps

module tb_digital_controller;
    logic reset, enable, input_a, input_b;
    logic output_y;
    integer i;
    integer errors;

    logic [4:0] vectors [0:15];
    // Each row: reset, enable, input_a, input_b, expected_output
    digital_controller dut (
        .reset(reset), .enable(enable), .input_a(input_a),
        .input_b(input_b), .output_y(output_y)
    );

    initial begin
        errors = 0;
        vectors[0]  = 5'b00000;
        vectors[1]  = 5'b00010;
        vectors[2]  = 5'b00100;
        vectors[3]  = 5'b00110;
        vectors[4]  = 5'b01000;
        vectors[5]  = 5'b01010;
        vectors[6]  = 5'b01100;
        vectors[7]  = 5'b01111;
        vectors[8]  = 5'b10000;
        vectors[9]  = 5'b10010;
        vectors[10] = 5'b10100;
        vectors[11] = 5'b10110;
        vectors[12] = 5'b11000;
        vectors[13] = 5'b11010;
        vectors[14] = 5'b11100;
        vectors[15] = 5'b11110;

        $display("case reset enable input_a input_b expected observed result");
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = vectors[i][4:1];
            #5;
            if (output_y === vectors[i][0])
                $display("T%02d   %0b     %0b      %0b       %0b       %0b       %0b      PASS",
                         i+1, reset, enable, input_a, input_b, vectors[i][0], output_y);
            else begin
                $display("T%02d   %0b     %0b      %0b       %0b       %0b       %0b      FAIL",
                         i+1, reset, enable, input_a, input_b, vectors[i][0], output_y);
                errors = errors + 1;
            end
        end

        if (errors == 0)
            $display("TESTBENCH PASS: all 16 supplied cases matched.");
        else
            $display("TESTBENCH FAIL: %0d mismatches.", errors);
        $finish;
    end
endmodule
