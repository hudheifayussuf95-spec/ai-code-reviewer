"""
reviewer.py
------------

Main entry point for the AI Code Reviewer project.

Simulates an AI evaluator comparing two code submissions
and providing a reasoning-based judgment.

Author: [Your Name]
Role: Junior Python Developer
"""

def review_code(answer_a: str, answer_b: str, explanation: str) -> None:
    """Prints a formatted review comparing two code answers."""
    print("AI Code Review Result")
    print("---------------------")

    print("\nAnswer A:")
    print(answer_a.strip())

    print("\nAnswer B:")
    print(answer_b.strip())

    print("\nEvaluation:")
    print(explanation.strip())


# Run example only when executed directly (not when imported)
if __name__ == "__main__":
    # Example comparison
    answer_a = """
def reverse_string(s):
    return s[::-1]
"""

    answer_b = """
def reverse_string(s):
    return s
"""

    explanation = """
Answer A is better because it correctly reverses the string using Python slicing.
Answer B simply returns the original string without modifying it.
"""

    review_code(answer_a, answer_b, explanation)
