from search import first_index

cases = [
    ([1, 2, 2, 2, 3], 2, 1),
    ([1, 3, 5], 3, 1),
    ([], 2, -1),
    ([1, 3, 5], 4, -1),
    ([7], 7, 0),
    ([4, 4, 4, 4], 4, 0),
    ([1, 1, 2], 1, 0),
    ([1, 2, 3], 3, 2),
]

if __name__ == "__main__":
    passed = 0
    for nums, target, expected in cases:
        actual = first_index(nums, target)
        ok = actual == expected
        passed += int(ok)
        print(f"{'PASS' if ok else 'FAIL'}  {nums}, target={target}")
        print(f"      expected={expected}, actual={actual}")
    print(f"Result: {passed}/{len(cases)} passed")
    raise SystemExit(int(passed != len(cases)))
