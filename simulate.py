"""Simple simulator and input validator for the Task 1 digital controller.

Logic reconstructed from the internship screenshots:
Y = NOT(reset) AND enable AND input_a AND input_b
"""

def digital_controller(reset, enable, input_a, input_b):
    values = [reset, enable, input_a, input_b]
    if any(value is None for value in values):
        raise ValueError("missing input")
    if any(value not in (0, 1) for value in values):
        raise ValueError("inputs must be 0 or 1")
    return int((not reset) and enable and input_a and input_b)


def main():
    print("V01 normal:", digital_controller(0, 1, 1, 1), "(expected 1)")

    try:
        digital_controller(0, 1, None, 1)
    except ValueError as error:
        print("V02 missing: REJECT:", error)

    try:
        digital_controller(0, 1, 2, 1)
    except ValueError as error:
        print("V03 constraint: REJECT:", error)


if __name__ == "__main__":
    main()
