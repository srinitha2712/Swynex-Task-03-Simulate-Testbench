# Swynex VLSI Design Internship — Task 03
## Simulate testbench

### Deliverables
- `digital_controller.sv`: combinational DUT inferred from the supplied practice truth table.
- `tb_digital_controller.sv`: SystemVerilog testbench for all 16 supplied cases.
- `practice_data_original.csv`: unchanged copy of the supplied practice input.
- `data_dictionary.csv`: supplied field definitions.
- `simulation_results.csv`: expected-versus-observed comparison for all 16 rows.
- `validation_results.csv`: completed validation-template rows.
- `run_validation.py`: reproducible Python checker and negative-input checks.
- `validation_evidence.txt`: captured execution output.

### Observed behavior / assumption
The supplied 16-row truth table is consistent with:
`output_y = (~reset) & enable & input_a & input_b`
This treats `reset=0` as the active reset/allow condition in this fictional dataset. The input data does not separately specify edge-triggered or sequential behavior, so the DUT is modeled as combinational. Confirm this interpretation with the reviewer if a different controller specification exists.

### Fields and units
`case_id` is a text identifier. `reset`, `enable`, `input_a`, `input_b`, and `expected_output` are single-bit binary values (0 or 1). No physical units are specified in the supplied data dictionary.

### Run the Python validation
From this folder:
`python run_validation.py`
The script rewrites `simulation_results.csv`, prints each comparison, and checks that missing and non-binary input examples are rejected.

### Run the SystemVerilog testbench (QuestaSim)
From the folder containing the two `.sv` files:
1. `vlog digital_controller.sv tb_digital_controller.sv`
2. `vsim -c tb_digital_controller -do "run -all; quit"`
Or open the project in QuestaSim, compile both files, start `tb_digital_controller`, and run to completion.

### Validation cases
1. Normal case: supplied row T08; expected 1, observed 1.
2. Missing-input case: synthetic row with `input_a` empty; rejected rather than silently replaced.
3. Constraint violation: synthetic row with `input_a=2`; rejected because input signals are restricted to {0,1}.

The two negative cases are data-validation checks, not valid binary hardware stimulus. They are labeled synthetic and are not mixed into the original 16 records.

### Limitations
- The assignment provides practice data rather than a full RTL specification.
- The combinational equation is inferred from the supplied truth table.
- No clock, timing, reset polarity specification, or sequential state behavior is provided.
- The Python runner is independent evidence for the table comparison; run the SV testbench in QuestaSim to produce simulator-native evidence if required by the reviewer.
