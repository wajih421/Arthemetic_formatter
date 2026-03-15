def arithmetic_arranger(problems, show_answers=False):
    if len(problems) > 5:
        return "Error: Too many problems."

    first_line = []
    second_line = []
    dashes_line = []
    results_line = []

    for items in problems:
        parts = items.split()
        num1 = parts[0]
        operator = parts[1]
        num2 = parts[2]

        # Error checking
        if not num1.isdigit() or not num2.isdigit():
            return "Error: Numbers must only contain digits."
        if operator not in ['+', '-']:
            return "Error: Operator must be '+' or '-'."
        if len(num1) > 4 or len(num2) > 4:
            return "Error: Numbers cannot be more than four digits."

        # Determine width
        greater = max(len(num1), len(num2))
        width = greater + 2  # operator + space

        # Lines
        first_line.append(num1.rjust(width))
        second_line.append(operator + " " + num2.rjust(width - 2))
        dashes_line.append("-" * width)

        # Result line
        if show_answers:
            if operator == '+':
                result = str(int(num1) + int(num2))
            else:
                result = str(int(num1) - int(num2))
            results_line.append(result.rjust(width))

    # Combine lines with 4 spaces between problems
    arranged_first = "    ".join(first_line)
    arranged_second = "    ".join(second_line)
    arranged_dashes = "    ".join(dashes_line)

    if show_answers:
        arranged_results = "    ".join(results_line)
        arranged_problems = arranged_first + "\n" + arranged_second + "\n" + arranged_dashes + "\n" + arranged_results
    else:
        arranged_problems = arranged_first + "\n" + arranged_second + "\n" + arranged_dashes

    return arranged_problems

# Test
print(arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"]))
print()
print(arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"], True))