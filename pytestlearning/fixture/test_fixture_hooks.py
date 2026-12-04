import pytest
import time

#Scope for fixtures
# function - default, runs for each test
# class - runs once for each class
# module - runs once for each module
# package - runs once for each package
# session - runs once for the entire test session

# @pytest.fixture(scope="module")
# def db_connection():
#     print("Connecting to database")
#     connection = "connected"
#     yield connection
#     connection = "disconnected"
#     print(f"Closing database connection: {connection}")
#     connection = None
#     time.sleep(2)


class TestDatabaseOperations:
    def test_db_connection(self, db_connection):
        assert db_connection == "connected"
        print("Database connection test passed")

    def test_db_connection_2(self, db_connection):
        assert db_connection == "connected"
        print("Database connection test 2 passed")


    class TestDatabaseOperationsForProduction:
        def test_db_connection(self, db_connection):
            assert db_connection == "connected"
            print("Database connection test passed for production")

        def test_db_connection_2(self, db_connection):
            assert db_connection == "connected"
            print("Database connection test 2 passed for production")

    