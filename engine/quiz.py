def generate_quiz(topic):
    topic = topic.lower()

    if "binary search" in topic:
        return [
            {
                "question": "Binary search requires data to be?",
                "options": ["Sorted", "Unsorted", "Random", "Dynamic"],
                "answer": "Sorted"
            },
            {
                "question": "Time complexity?",
                "options": ["O(n)", "O(log n)", "O(1)", "O(n^2)"],
                "answer": "O(log n)"
            },
            {
                "question": "Main idea?",
                "options": ["Divide", "Sort", "Swap", "Merge"],
                "answer": "Divide"
            }
        ]

    elif "stack" in topic:
        return [
            {
                "question": "Stack follows?",
                "options": ["FIFO", "LIFO", "Random", "None"],
                "answer": "LIFO"
            },
            {
                "question": "Operation?",
                "options": ["Push", "Pop", "Peek", "All"],
                "answer": "All"
            },
            {
                "question": "Used in?",
                "options": ["Recursion", "Queue", "Sorting", "Hashing"],
                "answer": "Recursion"
            }
        ]

    elif "queue" in topic:
        return [
            {
                "question": "Queue follows?",
                "options": ["FIFO", "LIFO", "Random", "None"],
                "answer": "FIFO"
            },
            {
                "question": "Insert operation?",
                "options": ["Push", "Enqueue", "Add", "Insert"],
                "answer": "Enqueue"
            },
            {
                "question": "Remove operation?",
                "options": ["Pop", "Delete", "Dequeue", "Remove"],
                "answer": "Dequeue"
            }
        ]

    else:
        return []
    

def evaluate_quiz(quiz, user_answers):
    score = 0

    for i in range(len(quiz)):
        if quiz[i]["answer"] == user_answers[i]:
            score += 1

    return score