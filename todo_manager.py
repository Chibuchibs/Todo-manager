print("=" * 35)
print("      To-Do List ".center(35))
print("=" * 35)

todo_list = ["Buy groceries", "Finish homework","call the dentist"]
task = [1,2,3]

for i in range(len(todo_list)):
    print(f"{task[i]}. {todo_list[i]}")

new_todo = input("\nEnter a new todo to add to the list: ")
todo_list.append(new_todo)
task.append(len(task) + 1)
print("\nUpdated To-Do List:")
for i in range(len(todo_list)):
    print(f"{task[i]}. {todo_list[i]}")

todo_list.pop(1)
task.pop(-1)
print("\nAfter removing the second item:")
for i in range(len(todo_list)):
    print(f"{task[i]}. {todo_list[i]}")

    #total number of tasks
print(f"\nTotal tasks: {len(todo_list)}")