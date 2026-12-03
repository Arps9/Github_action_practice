# this code for demo

def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count


def find_maximum(numbers):
    return max(numbers)


def main():
    marks = [85, 90, 78, 92, 88]

    average = calculate_average(marks)
    maximum = find_maximum(marks)

    print("Student Marks:", marks)
    print("Average Marks:", average)
    print("Highest Marks:", maximum)


if __name__ == "__main__":
    main()
