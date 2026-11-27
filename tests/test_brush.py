import Brush

brush = Brush.Brush(1, (255,255,255), 'brush')
def test_change_mode():
    brush.change_mode('new_mode')
    assert brush.mode == 'new_mode'


def test_change_color():
    brush.change_color((255,0,255))
    assert brush.color == (255,0,255)

    brush.change_color((0,255,255))
    assert brush.color == (0,255,255)


def test_change_size():
    brush.change_size(128)
    assert brush.size == 128


def test_swap_mode():
    brush.swap_mode('new_mode', 'new_mode2')
    assert brush.mode == 'new_mode2'
    assert brush.last_mode == 'new_mode'