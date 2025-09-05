from game import rotate, merge_row, rotate_merge

def test_rotate_func() :
    map = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
        ]
    cw = rotate(True, map)
    assert cw[0] == [7, 4, 1]
    assert cw[1] == [8, 5, 2]
    assert cw[2] == [9, 6, 3]
    ccw = rotate(False, map)
    assert ccw[0] == [3, 6, 9]
    assert ccw[1] == [2, 5, 8]
    assert ccw[2] == [1, 4, 7]


def test_merge() :
    l = [1, 2, 3, 4]
    assert merge_row(l) == [1, 2, 3, 4]
    l = [2, 2, 0, 0]
    assert merge_row(l) == [4, 0, 0, 0]
    l = [0, 2, 2, 0]
    assert merge_row(l) == [4, 0, 0, 0]
    l = [2, 0, 0, 2]
    assert merge_row(l) == [4, 0, 0, 0]