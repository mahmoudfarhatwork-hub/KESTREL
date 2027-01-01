from kestrel.verification import can_mark_reproduced

def test_one_reproduction_is_not_enough():
    assert can_mark_reproduced(1) is False

def test_two_reproductions_meet_count_threshold():
    assert can_mark_reproduced(2) is True
