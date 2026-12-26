from code_logic import divide
def test_divide():
    assert divide(10, 2) == 5
    assert divide(10, 0) == None
test_divide()