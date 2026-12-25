
import math


def full_adder(a, b, cin, observed_sum=None, observed_carry=None):
    # Validate digital inputs
    for bit in [a, b, cin, observed_sum, observed_carry]:
        if bit is not None and (
            type(bit) is not int or bit not in (0, 1)
        ):
            raise ValueError("Digital values must be 0 or 1.")

    if None in (a, b, cin):
        raise ValueError("All three inputs are required.")

    expected_sum = a ^ b ^ cin
    expected_carry = (a & b) | ((a ^ b) & cin)

    result = {
        "expected_sum": expected_sum,
        "expected_carry": expected_carry
    }

    if observed_sum is not None:
        result["sum_correct"] = observed_sum == expected_sum

    if observed_carry is not None:
        result["carry_correct"] = observed_carry == expected_carry

    return result


def calculate_voltage(work, charges):
    # V = W / q
    if type(work) not in (int, float) or not math.isfinite(work):
        raise ValueError("Work must be a finite number.")

    if not isinstance(charges, list) or not charges:
        raise ValueError("At least one charge is required.")

    results = []

    for charge in charges:
        if (
            type(charge) not in (int, float)
            or not math.isfinite(charge)
            or charge == 0
        ):
            raise ValueError("Charge must be finite and nonzero.")

        voltage = work / charge

        if not math.isfinite(voltage):
            raise ValueError("Voltage is outside the numerical range.")

        results.append({
            "work_joules": work,
            "charge_coulombs": charge,
            "voltage_volts": voltage
        })

    return results


if __name__ == "__main__":
    # Check all eight full-adder input combinations.
    for a in (0, 1):
        for b in (0, 1):
            for cin in (0, 1):
                result = full_adder(a, b, cin)
                assert result["expected_sum"] == (a + b + cin) % 2
                assert result["expected_carry"] == (a + b + cin) // 2

    print("All 8 full-adder tests passed.")

    result = full_adder(1, 1, 0, 1, 0)
    assert result["sum_correct"] is False
    assert result["carry_correct"] is False

    print("Fault detection test passed.")

    voltage = calculate_voltage(25, [5, -10])
    assert voltage[0]["voltage_volts"] == 5
    assert voltage[1]["voltage_volts"] == -2.5

    print("Voltage calculation tests passed.")
    print(voltage)
