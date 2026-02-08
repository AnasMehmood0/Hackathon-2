"""
Unit tests for the Task class.
"""
import unittest
from src.main import Task


class TestTask(unittest.TestCase):
    """Test cases for the Task class."""

    def test_task_creation(self):
        """Test creating a new task with id, description, and completion status."""
        task = Task(1, "Test task", False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Test task")
        self.assertEqual(task.completed, False)

    def test_task_default_completion_status(self):
        """Test that task is not completed by default."""
        task = Task(1, "Test task")
        self.assertEqual(task.completed, False)

    def test_task_str_representation(self):
        """Test the string representation of a task."""
        task = Task(1, "Test task", False)
        self.assertEqual(str(task), "[○] 1: Test task")

        task.completed = True
        self.assertEqual(str(task), "[✓] 1: Test task")


if __name__ == "__main__":
    unittest.main()