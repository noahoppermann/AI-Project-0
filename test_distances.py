from distances import manhattan, euclidean, chebyshev

def test_manhattan():
    assert manhattan((1, 2), (3, 4)) == 4
    assert manhattan((6, 3, 5, 6, 2), (34, 123, 123, 4, 4)) == 270

def test_euclidean():
    assert euclidean((0, 0), (3, 4)) == 5
    assert euclidean((6, 3, 5, 6, 2), (34, 123, 123, 4, 4)) == 170.6341114783325

def test_chebyshev():
    assert chebyshev((0, 0), (3, 4)) == 4
    assert chebyshev((6, 3, 5, 6, 2), (34, 123, 123, 4, 4)) == 120