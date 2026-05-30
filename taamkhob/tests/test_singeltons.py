from taamkhob.infrastructure.db_manager import DatabaseManager


def test_singleton():

    db1 = DatabaseManager()

    db2 = DatabaseManager()

    assert db1 is db2