from inventory import count


def test_count_empty():
    assert count([]) == 0
