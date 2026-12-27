import os

def test_image():
    p = os.path.join(os.path.dirname(__file__), "cat.jpg")
    data = open(p, "rb").read()
    assert data[:2] == b"\xff\xd8"  # JPEG, allowed by the gate
    assert 0 < len(data) <= 1048576
