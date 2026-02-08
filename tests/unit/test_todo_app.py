"""
Unit tests for the TodoApp class.
"""
import unittest
from src.main import TodoApp


class TestTodoApp(unittest.TestCase):
    """Test cases for the TodoApp class."""

    def setUp(self):
        """Set up a fresh TodoApp for each test."""
        self.app = TodoApp()

    def test_add_task_success(self):
        """Test adding a new task successfully."""
        self.app.add_task("Test task")
        self.assertEqual(len(self.app.tasks), 1)
        self.assertEqual(self.app.tasks[0].id, 1)
        self.assertEqual(self.app.tasks[0].description, "Test task")
        self.assertEqual(self.app.tasks[0].completed, False)

    def test_add_task_empty_description(self):
        """Test that adding a task with empty description shows error."""
        # Capture print output by redirecting stdout
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.add_task("")
            output = captured_output.getvalue()
            self.assertIn("Error: Task description cannot be empty", output)
        finally:
            sys.stdout = old_stdout

    def test_add_multiple_tasks(self):
        """Test adding multiple tasks with sequential IDs."""
        self.app.add_task("First task")
        self.app.add_task("Second task")

        self.assertEqual(len(self.app.tasks), 2)
        self.assertEqual(self.app.tasks[0].id, 1)
        self.assertEqual(self.app.tasks[1].id, 2)
        self.assertEqual(self.app.tasks[0].description, "First task")
        self.assertEqual(self.app.tasks[1].description, "Second task")

    def test_view_tasks_empty(self):
        """Test viewing tasks when the list is empty."""
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.view_tasks()
            output = captured_output.getvalue()
            self.assertIn("No tasks found", output)
        finally:
            sys.stdout = old_stdout

    def test_view_tasks_with_tasks(self):
        """Test viewing tasks when tasks exist."""
        self.app.add_task("Test task")
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.view_tasks()
            output = captured_output.getvalue()
            self.assertIn("Test task", output)
            self.assertIn("[○] 1:", output)
        finally:
            sys.stdout = old_stdout

    def test_update_task_success(self):
        """Test updating a task's description."""
        self.app.add_task("Original task")
        self.app.update_task(1, "Updated task")

        self.assertEqual(self.app.tasks[0].description, "Updated task")

    def test_update_task_nonexistent(self):
        """Test that updating a non-existent task shows error."""
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.update_task(999, "Updated task")
            output = captured_output.getvalue()
            self.assertIn("Error: Task with ID 999 not found", output)
        finally:
            sys.stdout = old_stdout

    def test_update_task_empty_description(self):
        """Test that updating with empty description shows error."""
        self.app.add_task("Original task")
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.update_task(1, "")
            output = captured_output.getvalue()
            self.assertIn("Error: Task description cannot be empty", output)
        finally:
            sys.stdout = old_stdout

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        self.app.add_task("Task to delete")
        self.app.delete_task(1)

        self.assertEqual(len(self.app.tasks), 0)

    def test_delete_task_nonexistent(self):
        """Test that deleting a non-existent task shows error."""
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.delete_task(999)
            output = captured_output.getvalue()
            self.assertIn("Error: Task with ID 999 not found", output)
        finally:
            sys.stdout = old_stdout

    def test_toggle_task_success(self):
        """Test toggling a task's completion status."""
        self.app.add_task("Test task")
        self.assertFalse(self.app.tasks[0].completed)

        self.app.toggle_task(1)
        self.assertTrue(self.app.tasks[0].completed)

        self.app.toggle_task(1)
        self.assertFalse(self.app.tasks[0].completed)

    def test_toggle_task_nonexistent(self):
        """Test that toggling a non-existent task shows error."""
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.toggle_task(999)
            output = captured_output.getvalue()
            self.assertIn("Error: Task with ID 999 not found", output)
        finally:
            sys.stdout = old_stdout


if __name__ == "__main__":
    unittest.main()