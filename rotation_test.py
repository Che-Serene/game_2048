import numpy as np
arr = np.array(range(1,10)).reshape((3,3))

def test_ratate_90() :
    r = list(zip(*arr[::-1]))
    assert r[0] == (7, 4, 1)
    assert r[1] == (8, 5, 2)
    assert r[2] == (9, 6, 3)
    l = list(zip(*arr))[::-1]
    assert l[0] == (3, 6, 9)
    assert l[1] == (2, 5, 8)
    assert l[2] == (1, 4, 7)
