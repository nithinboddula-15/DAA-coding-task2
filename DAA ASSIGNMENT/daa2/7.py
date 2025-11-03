import math

def compute_distance(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def simple_check(pts):
    min_distance = float('inf')
    best_pair = None
    count = len(pts)
    for i in range(count):
        for j in range(i + 1, count):
            dist = compute_distance(pts[i], pts[j])
            if dist < min_distance:
                min_distance = dist
                best_pair = (pts[i], pts[j])
    return best_pair, min_distance

def find_closest(pts):
    pts = sorted(pts)
    return recursive_closest(pts)

def recursive_closest(pts):
    n = len(pts)
    if n <= 3:
        return simple_check(pts)
    mid_index = n // 2
    left_pair, left_dist = recursive_closest(pts[:mid_index])
    right_pair, right_dist = recursive_closest(pts[mid_index:])
    best_dist = min(left_dist, right_dist)
    best_pair = left_pair if left_dist < right_dist else right_pair

    mid_x_val = pts[mid_index][0]
    strip_points = [p for p in pts if abs(p[0] - mid_x_val) < best_dist]
    strip_points.sort(key=lambda x: x[1])
    for i in range(len(strip_points)):
        for j in range(i + 1, min(i + 7, len(strip_points))):
            current_dist = compute_distance(strip_points[i], strip_points[j])
            if current_dist < best_dist:
                best_dist = current_dist
                best_pair = (strip_points[i], strip_points[j])
    return best_pair, best_dist

if __name__ == "__main__":
    num = int(input())
    pts = [tuple(map(float, input().split())) for _ in range(num)]
    result_pair, result_dist = find_closest(pts)
    print(result_pair, result_dist)