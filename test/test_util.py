from app.utils import split_input

def test_split_input():
    assert split_input("\'hello    world\'") == ["hello    world"]
    assert split_input("\'hello\'\'world") == ["helloworld"]
    assert split_input("hello\'\'world") == ["helloworld"]
