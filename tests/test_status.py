from freefall_connect.server import status

def test_status():
    assert "consent" in status()
