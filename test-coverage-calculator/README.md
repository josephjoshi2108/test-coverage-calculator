# Test Coverage Calculator

This project simulates test execution against a hypothetical calculator module and calculates test coverage metrics.

## Objective

The objective of this project is to demonstrate how test coverage can be measured by tracking executed statements and branches during a simulated test run.

## Files Included

- `calculator_module.py` - Hypothetical calculator module with simple functions and branches
- `coverage_calculator.py` - Python script that simulates test execution and calculates coverage
- `sample_output.txt` - Sample output generated from running the script
- `README.md` - Project documentation

## Coverage Metrics Implemented

This project calculates two types of test coverage:

### 1. Statement Coverage

Statement coverage measures how many executable statements were executed during testing.

Formula:

    Statement Coverage = Executed Statements / Total Statements * 100

### 2. Branch Coverage

Branch coverage measures how many decision branches were executed during testing.

Formula:

    Branch Coverage = Executed Branches / Total Branches * 100

## Hypothetical Module

The sample module includes calculator functions:

- add
- subtract
- multiply
- divide
- check_number_type

The `divide` function includes a branch for divide-by-zero handling.

The `check_number_type` function includes branches for positive, negative, and zero values.

## How to Run

Make sure Python is installed.

Run the script using:

    python3 coverage_calculator.py

## Sample Output

The script generates a coverage report and writes it to:

    sample_output.txt

Example result:

    Statement Coverage: 85.71%
    Branch Coverage: 60.0%

## Coverage Gaps Identified

The sample test execution does not cover:

- Divide-by-zero handling
- Zero number classification

These uncovered areas appear in the missed statements and missed branches sections of the output.

## Notes

This is a simulated coverage calculator designed to demonstrate the concept of statement and branch coverage without using external coverage tools.