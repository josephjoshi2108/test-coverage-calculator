"""
Test Coverage Calculator

This script simulates test execution against a hypothetical calculator module
and calculates two types of test coverage:

1. Statement Coverage
2. Branch Coverage

Formula:
Statement Coverage = Executed Statements / Total Statements * 100
Branch Coverage = Executed Branches / Total Branches * 100
"""

from calculator_module import add, subtract, multiply, divide, check_number_type


# All possible statements in the hypothetical calculator module
ALL_STATEMENTS = {
    "S1", "S2", "S3", "S4", "S5", "S6", "S7",
    "S8", "S9", "S10", "S11", "S12", "S13", "S14"
}

# All possible branches in the hypothetical calculator module
ALL_BRANCHES = {
    "B1_divide_by_zero_true",
    "B1_divide_by_zero_false",
    "B2_number_positive",
    "B2_number_negative",
    "B2_number_zero"
}


def calculate_coverage(executed_items, total_items):
    """
    Generic function to calculate coverage percentage.
    """
    return round((len(executed_items) / len(total_items)) * 100, 2)


def simulate_test_execution():
    """
    Simulates a sample test suite execution.

    The test suite does not cover every statement and branch intentionally.
    This helps demonstrate both covered and missed areas.
    """

    executed_statements = set()
    executed_branches = set()

    # Test Case 1: Verify add function
    add(5, 3)
    executed_statements.update(["S1", "S2"])

    # Test Case 2: Verify subtract function
    subtract(10, 4)
    executed_statements.update(["S3", "S4"])

    # Test Case 3: Verify multiply function
    multiply(6, 2)
    executed_statements.update(["S5", "S6"])

    # Test Case 4: Verify divide function with valid denominator
    divide(20, 5)
    executed_statements.update(["S7", "S9", "S10"])
    executed_branches.add("B1_divide_by_zero_false")

    # Test Case 5: Verify positive number type
    check_number_type(8)
    executed_statements.update(["S11", "S12"])
    executed_branches.add("B2_number_positive")

    # Test Case 6: Verify negative number type
    check_number_type(-3)
    executed_statements.update(["S11", "S13"])
    executed_branches.add("B2_number_negative")

    return executed_statements, executed_branches


def generate_coverage_report():
    """
    Generates and prints the test coverage report.
    """

    executed_statements, executed_branches = simulate_test_execution()

    missed_statements = ALL_STATEMENTS - executed_statements
    missed_branches = ALL_BRANCHES - executed_branches

    statement_coverage = calculate_coverage(executed_statements, ALL_STATEMENTS)
    branch_coverage = calculate_coverage(executed_branches, ALL_BRANCHES)

    report = f"""
Test Coverage Report
====================

Statement Coverage:
{statement_coverage}%

Branch Coverage:
{branch_coverage}%

Total Statements:
{len(ALL_STATEMENTS)}

Executed Statements:
{len(executed_statements)}

Missed Statements:
{len(missed_statements)}

Total Branches:
{len(ALL_BRANCHES)}

Executed Branches:
{len(executed_branches)}

Missed Branches:
{len(missed_branches)}

Executed Statement IDs:
{sorted(executed_statements)}

Missed Statement IDs:
{sorted(missed_statements)}

Executed Branch IDs:
{sorted(executed_branches)}

Missed Branch IDs:
{sorted(missed_branches)}

Summary:
The simulated test suite covers basic calculator operations, valid division,
positive number classification, and negative number classification. It does not
cover divide-by-zero handling or zero number classification, so those appear as
coverage gaps.
"""

    print(report)

    with open("sample_output.txt", "w", encoding="utf-8") as file:
        file.write(report)


if __name__ == "__main__":
    generate_coverage_report()