"""
Integration tests for the CLI commands.
"""
import unittest
from src.services.task_service import TaskService
from src.cli.menu import CLIMenu


class TestCLIMenu(unittest.TestCase):
    """Integration tests for the CLIMenu."""

    def setUp(self):
        """Set up a fresh TaskService and CLIMenu for each test."""
        self.service = TaskService()
        # Clear all tasks to start with a clean state
        self.service.storage.clear_all()
        self.cli = CLIMenu(self.service)

    def test_add_and_list_tasks(self):
        """Test adding tasks and then listing them."""
        # Add a task
        add_result = self.cli.handle_add("Buy groceries")
        self.assertIn("Task added with ID: 1", add_result)

        # List tasks
        list_result = self.cli.handle_list()
        self.assertIn("[○] 1: Buy groceries", list_result)

        # Add another task
        add_result2 = self.cli.handle_add("Walk the dog")
        self.assertIn("Task added with ID: 2", add_result2)

        # List all tasks
        list_result2 = self.cli.handle_list()
        self.assertIn("[○] 1: Buy groceries", list_result2)
        self.assertIn("[○] 2: Walk the dog", list_result2)

    def test_update_task(self):
        """Test updating a task's description."""
        # Add a task
        self.cli.handle_add("Original task")

        # Update the task
        update_result = self.cli.handle_update(1, "Updated task")
        self.assertEqual("Task 1 updated", update_result)

        # Verify the update by listing
        list_result = self.cli.handle_list()
        self.assertIn("[○] 1: Updated task", list_result)
        self.assertNotIn("Original task", list_result)

    def test_delete_task(self):
        """Test deleting a task."""
        # Add tasks
        self.cli.handle_add("Task to keep")
        self.cli.handle_add("Task to delete")

        # Delete one task
        delete_result = self.cli.handle_delete(2)
        self.assertEqual("Task 2 deleted", delete_result)

        # Verify the deletion by listing
        list_result = self.cli.handle_list()
        self.assertIn("[○] 1: Task to keep", list_result)
        self.assertNotIn("Task to delete", list_result)

    def test_toggle_task(self):
        """Test toggling a task's completion status."""
        # Add a task
        self.cli.handle_add("Incomplete task")

        # Toggle the task to complete
        toggle_result = self.cli.handle_toggle(1)
        self.assertIn("Task 1 completion status updated to completed", toggle_result)

        # Verify the toggle by listing
        list_result = self.cli.handle_list()
        self.assertIn("[✓] 1: Incomplete task", list_result)

        # Toggle back to incomplete
        toggle_result2 = self.cli.handle_toggle(1)
        self.assertIn("Task 1 completion status updated to incomplete", toggle_result2)

        # Verify the second toggle
        list_result2 = self.cli.handle_list()
        self.assertIn("[○] 1: Incomplete task", list_result2)

    def test_error_handling_nonexistent_task(self):
        """Test error handling for operations on non-existent tasks."""
        # Try to update a non-existent task
        update_result = self.cli.handle_update(999, "New description")
        self.assertIn("Error: Task with ID 999 not found", update_result)

        # Try to delete a non-existent task
        delete_result = self.cli.handle_delete(999)
        self.assertIn("Error: Task with ID 999 not found", delete_result)

        # Try to toggle a non-existent task
        toggle_result = self.cli.handle_toggle(999)
        self.assertIn("Error: Task with ID 999 not found", toggle_result)

    def test_empty_task_list(self):
        """Test listing when no tasks exist."""
        list_result = self.cli.handle_list()
        self.assertEqual("No tasks found", list_result)


if __name__ == "__main__":
    unittest.main()