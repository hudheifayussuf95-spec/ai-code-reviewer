"""
examples.py
------------

Contains sample prompts and code answers
to demonstrate the AI Code Reviewer logic.
"""

# Example 1
prompt = "Write a function to check if a number is even"

answer_a = """
def is_even(n):
    return n % 2 == 0
"""

answer_b = """
def is_even(n):
    return n % 3 == 0
"""

print("Prompt:", prompt)
print("Better Answer: A")
print("Reason: Answer A correctly checks if the number is divisible by 2.")


# Example 2
prompt = "Write a Python function to sum numbers in a list"

answer_a = """
def sum_list(numbers):
    return sum(numbers)
"""

answer_b = """
def sum_list(numbers):
    total = 0
    for n in numbers:
        total += n
    return total
"""

print("\nPrompt:", prompt)
print("Better Answer: Both")
print("Reason: Both answers are correct. Answer B shows the logic step-by-step.")
