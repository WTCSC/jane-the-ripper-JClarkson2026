import pytest
from jane import getHash, stripString

def test_getHash():
    """Test the getHash function with known inputs and outputs."""
    assert getHash("password") == "5f4dcc3b5aa765d61d8327deb882cf99"
    assert getHash("123456") == "e10adc3949ba59abbe56e057f20f883e"
    assert getHash("") == "d41d8cd98f00b204e9800998ecf8427e"

def test_stripString():
    """Test the stripString function with various inputs."""
    assert stripString("  hello  ") == "hello"
    assert stripString("\nworld\n") == "world"
    assert stripString("   ") == ""
    assert stripString("") == ""