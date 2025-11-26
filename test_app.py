from app import add_task, list_tasks, remove_task

def test_add_task():
    add_task("Test item")
    assert "Test item" in list_tasks()

def test_remove_task():
    add_task("Remove me")
    assert remove_task("Remove me") == True
    assert "Remove me" not in list_tasks()
