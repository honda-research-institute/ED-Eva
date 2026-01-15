import argparse

from package_name.Calculator import Calculator


def main():
    parser = argparse.ArgumentParser(description="Two arguments for calculator.")
    parser.add_argument("number_1", type=int, help="Enter first number")
    parser.add_argument("number_2", type=int, help="Enter second number")
    parser.add_argument(
        "operation", type=str, help="Enter operator: add, sub, mul, div"
    )
    args = parser.parse_args()

    number_1 = args.number_1
    number_2 = args.number_2
    operation = args.operation

    c = Calculator(number_1, number_2)
    if operation == "add":
        print(c.add_nums())
    elif operation == "sub":
        print(c.sub_nums())
    elif operation == "mul":
        print(c.mul_nums())
    elif operation == "div":
        print(c.div_nums())
    else:
        print("Invalid operator")


if __name__ == "__main__":
    main()
