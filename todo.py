def add_task(tasks, task_name):
    tasks.append(task_name)
    return tasks


def format_task(index, task_name):
    return f"{index}. {task_name}"


def main():
    tasks = []
    for item in ["장보기", "운동하기", "독서하기"]:
        tasks = add_task(tasks, item)

    for i, task in enumerate(tasks, start=1):
        print(format_task(i, task))


if __name__ == "__main__":
    main()
