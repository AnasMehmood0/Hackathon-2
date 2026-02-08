"""
Integration tests for the menu functionality.
"""
import unittest
from src.main import TodoApp


class TestMenuIntegration(unittest.TestCase):
    """Integration tests for the menu functionality."""

    def setUp(self):
        """Set up a fresh TodoApp for each test."""
        self.app = TodoApp()

    def test_full_workflow_add_view_update_toggle_delete(self):
        """Test the complete workflow: add, view, update, toggle, delete."""
        # Add tasks
        self.app.add_task("First task")
        self.app.add_task("Second task")

        # Verify tasks were added
        self.assertEqual(len(self.app.tasks), 2)
        self.assertEqual(self.app.tasks[0].description, "First task")
        self.assertEqual(self.app.tasks[1].description, "Second task")

        # Toggle first task completion
        self.app.toggle_task(1)
        self.assertTrue(self.app.tasks[0].completed)

        # Update second task
        self.app.update_task(2, "Updated second task")
        self.assertEqual(self.app.tasks[1].description, "Updated second task")

        # Delete first task
        self.app.delete_task(1)
        self.assertEqual(len(self.app.tasks), 1)
        self.assertEqual(self.app.tasks[0].id, 2)  # Remaining task should have ID 2
        self.assertEqual(self.app.tasks[0].description, "Updated second task")

    def test_error_handling_consistency(self):
        """Test that error handling is consistent across operations."""
        import sys
        from io import StringIO

        # Test all operations with invalid ID
        operations = [
            lambda: self.app.update_task(999, "desc"),
            lambda: self.app.delete_task(999),
            lambda: self.app.toggle_task(999)
        ]

        for op in operations:
            old_stdout = sys.stdout
            sys.stdout = captured_output = StringIO()

            try:
                op()
                output = captured_output.getvalue()
                self.assertIn("Error: Task with ID 999 not found", output)
            finally:
                sys.stdout = old_stdout

    def test_empty_description_validation(self):
        """Test that empty descriptions are consistently rejected."""
        import sys
        from io import StringIO

        # Add task with empty description
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.add_task("")
            output = captured_output.getvalue()
            self.assertIn("Error: Task description cannot be empty", output)
        finally:
            sys.stdout = old_stdout

        # Add a valid task first
        self.app.add_task("Valid task")

        # Update with empty description
        old_stdout = sys.stdout
        sys.stdout = captured_output = StringIO()

        try:
            self.app.update_task(1, "")
            output = captured_output.getvalue()
            self.assertIn("Error: Task description cannot be empty", output)
        finally:
            sys.stdout = old_stdout

    def test_task_id_uniqueness(self):
        """Test that task IDs are unique and sequential."""
        # Add several tasks
        for i in range(5):
            self.app.add_task(f"Task {i+1}")

        # Verify IDs are sequential starting from 1
        expected_ids = [1, 2, 3, 4, 5]
        actual_ids = [task.id for task in self.app.tasks]
        self.assertEqual(actual_ids, expected_ids)

        # Delete a task in the middle
        self.app.delete_task(3)

        # Add another task - it should get the next available ID
        self.app.add_task("Task 6")
        self.assertEqual(self.app.tasks[-1].id, 6)  # Should be 6, not 3


if __name__ == "__main__":
    unittest.main()