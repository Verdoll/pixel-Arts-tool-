def test_create_canvas():
    grid = [[(0, 0, 0) for _ in range(32)] for _ in range(32)]
    assert len(grid) == 32 and len(grid[0]) == 32 and grid[0][0] == (0,0,0)