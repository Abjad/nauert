import nauert


def test_public_exports_exist():
    missing = [name for name in nauert.__all__ if not hasattr(nauert, name)]
    assert not missing, missing


def test_public_exports_are_unique():
    names = nauert.__all__
    assert len(names) == len(set(names))


def test_wildcard_import():
    namespace = {}
    exec("from nauert import *", {}, namespace)
    assert set(namespace) == set(nauert.__all__)
    for name in nauert.__all__:
        assert namespace[name] is getattr(nauert, name)
