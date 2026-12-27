# Task 1 – Specify Logic
## Simulated Digital Controller | VLSI Design Internship

### Objective
Specify a simple digital controller from the supplied fictional practice data, document its logic and assumptions, and demonstrate validation.

### Inputs and output
- `reset`: active-high reset signal (0 = inactive, 1 = asserted)
- `enable`: enable signal
- `input_a`: binary input A
- `input_b`: binary input B
- `expected_output`: expected controller output
- `case_id`: synthetic test identifier; preserve as text

### Logic derived from the 16 screenshot records
The output is HIGH only when reset is LOW and enable, input A, and input B are all HIGH.

`Y = NOT(reset) AND enable AND input_a AND input_b`

Equivalent Boolean notation: `Y = R' · E · A · B`.

### Clock and reset assumptions
The supplied input data has no clock field. This deliverable therefore specifies a combinational function: output is determined by the current input values and no internal state is stored.

Reset is assumed active-high and dominant. When `reset=1`, output is 0 regardless of the other inputs.

If implemented later as a clocked sequential block, the clock edge and synchronous/asynchronous reset behavior must be confirmed; they cannot be inferred from this CSV.

### Validation
- V01 normal input: `(reset, enable, A, B) = (0,1,1,1)`; expected 1, observed 1.
- V02 missing input: `input_a` is absent; validation rejects the record and does not calculate an output.
- V03 constraint violation: `input_a=2`; validation rejects the record because each signal must be 0 or 1.

The simulation program also checks all 16 supplied practice rows against the Boolean expression.

### Limitations and provenance
The practice rows and field descriptions were transcribed from the screenshots provided in this chat. They should be compared with the original CSV files supplied by the internship before final submission. The dataset is fictional practice data, not real customer or production data.

Missing-input and out-of-range handling are input-validation rules added for this exercise; they are not additional hardware behavior specified by the supplied binary dataset. No clock frequency, propagation delay, physical implementation, or timing behavior is specified.

### Files
- `practice-data.csv` – reconstructed 16 practice records
- `data-dictionary.csv` – field descriptions
- `truth-table.csv` – truth table
- `validation-results.csv` – three validation cases
- `simulate.py` – reproducible Python checker
- `validation-log.txt` – output from running the checker
- `Task1_Final_Report.pdf` – formatted report
