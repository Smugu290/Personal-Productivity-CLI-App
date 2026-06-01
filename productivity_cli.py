#!/usr/bin/env python3
"""Personal Productivity CLI App

Features:
- add tasks
- view tasks
- save tasks
- exit menu
"""

import json
import os
from pathlib import Path

TASKS_FILE = Path("tasks.json")


def load_tasks() -> list[dict[str, str]]:
    if TASKS_FILE.exists():
        try:
            with TASKS_FILE.open("r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            print("Warning: Could not read existing tasks file. Starting with an empty task list.")
    return []


def save_tasks(tasks: list[dict[str, str]]) -> None:
    try:
        with TASKS_FILE.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2)
        print(f"Tasks saved to {TASKS_FILE}")
    except IOError as error:
        print(f"Error saving tasks: {error}")


def prompt_task() -> dict[str, str]:
    title = input("Task title: ").strip()
    description = input("Task description: ").strip()
    return {
        "title": title or "Untitled Task",
        "description": description or "No description provided",
    }


def print_tasks(tasks: list[dict[str, str]]) -> None:
    if not tasks:
        print("No tasks available. Add a task first.")
        return

    print("\n=== Current Tasks ===")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task['title']}")
        print(f"   Description: {task['description']}")
    print("=====================\n")


def print_menu() -> None:
    print("\nPersonal Productivity CLI App")
    print("1. Add task")
    print("2. View tasks")
    print("3. Save tasks")
    print("4. Exit")


def main() -> None:
    tasks = load_tasks()

    while True:
        print_menu()
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            task = prompt_task()
            tasks.append(task)
            print(f"Task added: {task['title']}")
        elif choice == "2":
            print_tasks(tasks)
        elif choice == "3":
            save_tasks(tasks)
        elif choice == "4":
            print("Exiting Productivity CLI App.")
            break
        else:
            print("Invalid selection. Enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
