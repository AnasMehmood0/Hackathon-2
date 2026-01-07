#!/usr/bin/env python3
"""
Interactive Todo application with in-memory storage.
Menu-driven interface for task management.
"""
import sys
from typing import List, Dict


class Task:
    """Represents a single todo item."""
    def __init__(self, task_id: int, description: str, completed: bool = False):
        self.id = task_id
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}: {self.description}"


class TodoApp:
    """Interactive Todo application with in-memory storage."""

    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, description: str):
        """Add a new task to the list."""
        if not description.strip():
            print("Error: Task description cannot be empty")
            return

        task = Task(self.next_id, description.strip())
        self.tasks.append(task)
        print(f"Task added with ID: {task.id}")
        self.next_id += 1

    def view_tasks(self):
        """Display all tasks."""
        if not self.tasks:
            print("No tasks found")
            return

        print("\n--- Task List ---")
        for task in self.tasks:
            print(task)
        print("--- End of List ---\n")

    def update_task(self, task_id: int, new_description: str):
        """Update a task's description."""
        if not new_description.strip():
            print("Error: Task description cannot be empty")
            return

        task = self.find_task_by_id(task_id)
        if task:
            task.description = new_description.strip()
            print(f"Task {task_id} updated")
        else:
            print(f"Error: Task with ID {task_id} not found")

    def delete_task(self, task_id: int):
        """Delete a task by ID."""
        task = self.find_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            print(f"Task {task_id} deleted")
        else:
            print(f"Error: Task with ID {task_id} not found")

    def toggle_task(self, task_id: int):
        """Toggle a task's completion status."""
        task = self.find_task_by_id(task_id)
        if task:
            task.completed = not task.completed
            status = "completed" if task.completed else "incomplete"
            print(f"Task {task_id} completion status updated to {status}")
        else:
            print(f"Error: Task with ID {task_id} not found")

    def find_task_by_id(self, task_id: int) -> Task:
        """Find a task by its ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def display_menu(self):
        """Display the main menu."""
        print("\n===== Todo Application =====")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Task Completion")
        print("6. Exit")
        print("============================")

    def get_task_id_input(self) -> int:
        """Get task ID input from user with validation."""
        try:
            task_id = int(input("Enter task ID: "))
            return task_id
        except ValueError:
            print("Error: Please enter a valid number for task ID")
            return None

    def run(self):
        """Main application loop."""
        print("Welcome to the Todo Application!")
        print("Tasks are stored in memory and will be lost when the program exits.")

        while True:
            self.display_menu()

            try:
                choice = input("Enter your choice (1-6): ").strip()

                if choice == "1":
                    # Add Task
                    description = input("Enter task description: ")
                    self.add_task(description)

                elif choice == "2":
                    # View Tasks
                    self.view_tasks()

                elif choice == "3":
                    # Update Task
                    task_id = self.get_task_id_input()
                    if task_id is not None:
                        new_description = input("Enter new description: ")
                        self.update_task(task_id, new_description)

                elif choice == "4":
                    # Delete Task
                    task_id = self.get_task_id_input()
                    if task_id is not None:
                        self.delete_task(task_id)

                elif choice == "5":
                    # Toggle Task
                    task_id = self.get_task_id_input()
                    if task_id is not None:
                        self.toggle_task(task_id)

                elif choice == "6":
                    # Exit
                    print("Thank you for using the Todo Application. Goodbye!")
                    break

                else:
                    print("Invalid choice. Please enter a number between 1-6.")

            except KeyboardInterrupt:
                print("\n\nApplication interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"An error occurred: {e}")


def main():
    """Main entry point."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()