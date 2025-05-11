from ecoecho_cli.cli import stat

def test_stat_returns_str():
    s = stat(7)
    assert isinstance(s, str)
