def array_rotation_detector(arr1: list, arr2: list) -> bool:
    if len(arr1) != len(arr2):
        return False
    if not arr1:
        return True
    n = len(arr1)
    doubled = arr1 + arr1
    for start in range(n):
        if doubled[start:start + n] == arr2:
            return True
    return False
