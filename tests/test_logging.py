import os

def test_log_file_exists():
    assert os.path.exists("logs/app.log")
