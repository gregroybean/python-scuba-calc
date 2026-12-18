# Scuba MOD & EAD Calculator

[scuba-calc.py](scuba-calc.py) is a Python command-line calculator for air and nitrox mixes containing **21% to 40% oxygen**. Enter the oxygen percentage to see two depths in feet and meters.

- **Maximum operating depth (MOD)** is the depth at which the mix reaches the program’s fixed oxygen partial pressure (PO₂) of 1.4 atmospheres absolute (ATA).
- **Equivalent air depth (EAD)** is the depth at which breathing air would give the same nitrogen partial pressure as breathing the selected mix **at its MOD**.

> [!WARNING]
> Use this calculator for education only. The displayed MOD is rounded and may exceed the calculated limit slightly. The program does not account for exposure time, decompression requirements, or personal training limits. Do not use it as your sole dive-planning tool.

## Quick start

You need Python 3.6 or later. No third-party packages are required. Open a terminal in the folder containing `scuba-calc.py` and run the command for your system.

| System | Command |
| --- | --- |
| Windows with the Python launcher | `py scuba-calc.py` |
| macOS or Linux | `python3 scuba-calc.py` |

Enter a whole number from `21` through `40` without the percent sign. For example, enter `32` for EAN32. The program prompts again if you enter a decimal, a percent sign, or an out-of-range value. It exits after one successful calculation.

## Example with 32% oxygen

```text
Enter the Percent of Oxygen (FO2): 32

PO2 = 1.4
FO2 = 32%
MOD = 111.4 feet / 33.8 meters
EAD = 91.3 feet / 27.7 meters
```

In this example, the calculator compares the nitrogen pressure of EAN32 at 111.4 feet with that of air at 91.3 feet. To calculate EAD for a different dive depth, you would need a calculator that accepts depth as an input.

## How the calculation works

The script converts the oxygen percentage to a fraction (`FO2`), treats the rest of the mix as nitrogen (`FN2`), and assumes air contains 79% nitrogen.

```text
FO2 = oxygen percentage / 100
FN2 = 1 - FO2
MOD = ((1.4 / FO2) - 1) × k
EAD = (FN2 × (MOD + k) / 0.79) - k
```

The script runs these formulas separately with `k = 33` for feet and `k = 10` for meters. It rounds MOD to one decimal place before calculating EAD, then rounds EAD to one decimal place. The two results can differ slightly from a direct unit conversion.

## Known issue in v1.1

Entering `29` produces an incorrect `FO2 = 28%` label. The depth calculations use the entered fraction of `0.29`. The discrepancy occurs when the script converts the fraction back to a percentage and truncates the floating-point result for display.

## Further reading

[Divers Alert Network — Breathing Gases](https://dan.org/alert-diver/article/breathing-gases/) covers nitrox, oxygen partial pressure, and maximum operating depth.
