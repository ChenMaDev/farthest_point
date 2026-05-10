import math
import csv
import os


def read_csv(filepath):
    points = []
    with open(filepath, 'r') as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            if len(row) >= 2:
                try:
                    x = float(row[0])
                    y = float(row[1])
                    points.append((x, y))
                except ValueError:
                    continue
    return points


def point_to_line_distance(px, py, x1, y1, x2, y2):
    numerator = abs((y2 - y1) * px - (x2 - x1) * py + x2 * y1 - y2 * x1)
    denominator = math.sqrt((y2 - y1) ** 2 + (x2 - x1) ** 2)
    if denominator == 0:
        return 0.0
    return numerator / denominator


def farthest_point_method(points):
    if len(points) < 2:
        raise ValueError("At least 2 points are required.")

    p_start = points[0]

    p_ultimate_idx = max(range(len(points)), key=lambda i: points[i][1])
    p_ultimate = points[p_ultimate_idx]

    idx_start = 0
    idx_end = p_ultimate_idx

    max_distance = -1.0
    p_yield_idx = None

    for i in range(idx_start + 1, idx_end):
        px, py = points[i]
        dist = point_to_line_distance(px, py,
                                      p_start[0], p_start[1],
                                      p_ultimate[0], p_ultimate[1])
        if dist > max_distance:
            max_distance = dist
            p_yield_idx = i

    if p_yield_idx is None:
        raise ValueError("No farthest point found between start and ultimate point.")
    p_yield = points[p_yield_idx]

    return p_ultimate, p_yield


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, 'data.csv')

    if not os.path.exists(csv_path):
        print(f"Error: '{csv_path}' not found.")
        return

    points = read_csv(csv_path)
    if len(points) < 2:
        print("Error: need at least 2 data points.")
        return

    p_ultimate, p_yield = farthest_point_method(points)

    print("=== Farthest Point Method Results ===")
    print(f"Ultimate Point:   ({p_ultimate[0]:.6f}, {p_ultimate[1]:.6f})")
    print(f"Yield Point:      ({p_yield[0]:.6f}, {p_yield[1]:.6f})")


if __name__ == '__main__':
    main()