"""
Unit tests for the TaskService.
"""
import unittest
from src.services.task_service import TaskService


class TestTaskService(unittest.TestCase):
    """Test cases for the TaskService."""

    def setUp(self):
        """Set up a fresh TaskService for each test."""
        self.service = TaskService()
        # Clear all tasks to start with a clean state
        self.service.storage.clear_all()

    def test_add_task_success(self):
        """Test adding a new task successfully."""
        task = self.service.add_task("Test task")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Test task")
        self.assertEqual(task.completed, False)

    def test_add_task_empty_description(self):
        """Test that adding a task with empty description raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.add_task("")

    def test_add_task_whitespace_description(self):
        """Test that adding a task with whitespace-only description raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.add_task("   ")

    def test_add_multiple_tasks(self):
        """Test adding multiple tasks with sequential IDs."""
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")

        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task1.description, "First task")
        self.assertEqual(task2.description, "Second task")

    def test_get_all_tasks_initially_empty(self):
        """Test that initially there are no tasks."""
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    def test_get_all_tasks_after_adding(self):
        """Test getting all tasks after adding some."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")

        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].description, "Task 1")
        self.assertEqual(tasks[1].description, "Task 2")

    def test_update_task_success(self):
        """Test updating a task's description."""
        original_task = self.service.add_task("Original task")
        updated_task = self.service.update_task(original_task.id, "Updated task")

        self.assertEqual(updated_task.id, original_task.id)
        self.assertEqual(updated_task.description, "Updated task")
        self.assertEqual(updated_task.completed, False)

    def test_update_task_nonexistent(self):
        """Test that updating a non-existent task raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.update_task(999, "Updated task")

    def test_update_task_empty_description(self):
        """Test that updating with empty description raises ValueError."""
        task = self.service.add_task("Original task")
        with self.assertRaises(ValueError):
            self.service.update_task(task.id, "")

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        task = self.service.add_task("Task to delete")
        result = self.service.delete_task(task.id)

        self.assertTrue(result)
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    def test_delete_task_nonexistent(self):
        """Test that deleting a non-existent task raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.delete_task(999)

    def test_toggle_task_success(self):
        """Test toggling a task's completion status."""
        task = self.service.add_task("Test task")
        self.assertFalse(task.completed)

        toggled_task = self.service.toggle_task(task.id)
        self.assertTrue(toggled_task.completed)

        toggled_task2 = self.service.toggle_task(task.id)
        self.assertFalse(toggled_task2.completed)

    def test_toggle_task_nonexistent(self):
        """Test that toggling a non-existent task raises ValueError."""
        with self.assertRaises(ValueError):
            self.service.toggle_task(999)


if __name__ == "__main__":
    unittest.main()