// Task 03: Fictional digital controller
// Behavior inferred from the supplied truth-table practice data.
module digital_controller (
    input  logic reset,
    input  logic enable,
    input  logic input_a,
    input  logic input_b,
    output logic output_y
);
    // The data indicates active-low reset behavior.
    assign output_y = (~reset) & enable & input_a & input_b;
endmodule
