# Farthest Point Method — Yield & Ultimate Point Detection

An algorithm for determining the **yield point** and **ultimate point** from uniaxial loading test data in civil engineering experiments.

## Purpose

In civil engineering material and component testing under monotonic uniaxial loading, the load-displacement (or stress-strain) curve is typically recorded. This program automatically identifies:

- **Ultimate Point** — the point with the maximum load (peak of the curve).
- **Yield Point** — determined by the farthest point method: the point on the curve between the start and the ultimate point that has the maximum perpendicular distance to the straight line connecting them.

This approach is widely used when a clear yield plateau is absent and an objective yield definition is required.

## Algorithm

1. Read `data.csv` (columns: `x, y`), where data points originate from the origin and trace along two polylines `k1` and `k2` (bilinear representation of the test curve).
2. Identify **Point 1** — the first data entry (starting point).
3. Identify **Point 2** — the data point with the maximum y-value (ultimate point).
4. Construct straight line **L** connecting Point 1 and Point 2.
5. Compute the perpendicular distance from every point between Point 1 and Point 2 to line **L**.
6. The point with the largest distance is the **yield point**.

## Output

```
=== Farthest Point Method Results ===
Ultimate Point:   (52.000000, 200.000000)
Yield Point:      (2.000000, 100.000000)
```

- **Ultimate Point**: coordinates of the peak load (极限点).
- **Yield Point**: coordinates of the farthest point (屈服点).

## File Structure

```
.
├── farthest_point_method.py    # Main program
├── data.csv                    # Input data (x, y columns)
├── requirements.txt            # Dependencies (none required)
└── README.md                   # This file
```

## Requirements

- Python 3.7+
- No external libraries required (uses only `math`, `csv`, `os` from the standard library).

## Usage

### 1. Prepare your data

Create a `data.csv` file in the same directory as the script. The file must have a header row followed by numeric `x, y` pairs:

```csv
x,y
0.0,0.0
0.5,25.0
1.0,50.0
...
```

The data should start from the origin (or near it) and represent a monotonic loading curve composed of two linear segments (`k1` and `k2`).

### 2. Run the program

```bash
python farthest_point_method.py
```

The results will be printed to the console.

### 3. Customize input file path

To use a different CSV file, modify the `csv_path` variable in the `main()` function, or pass the path as a command-line argument (extend as needed).

## How It Works — Mathematical Detail

Given two points `P1(x1, y1)` and `P2(x2, y2)`, the perpendicular distance from an arbitrary point `P(x0, y0)` to the line through `P1` and `P2` is:

```
d = |(y2 - y1)·x0 - (x2 - x1)·y0 + x2·y1 - y2·x1| / √((y2 - y1)² + (x2 - x1)²)
```

The program iterates over all points between `P1` and `P2` (exclusive) and selects the one maximizing `d`.

## Example Data Description

The included `data.csv` simulates a typical bilinear load-displacement curve:

| Segment | Slope   | Description                |
|---------|---------|----------------------------|
| k1      | ~50     | Initial elastic stiffness  |
| k2      | ~2      | Post-yield hardening       |

- Points 1–21 trace along `k1` from `(0, 0)` to `(2.0, 100.0)`.
- Points 22–45 trace along `k2` from `(2.5, 102.0)` to `(52.0, 200.0)`.

Expected result: yield point at approximately `(2.0, 100.0)`, ultimate point at `(52.0, 200.0)`.

## License

MIT