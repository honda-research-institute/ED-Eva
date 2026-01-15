import csv
from pathlib import Path

from package_name.Calculator import Calculator


def main():
    # Ensure paths are always relative to the script location
    script_dir = Path(__file__).resolve().parent
    project_root = script_dir.parent
    data_file = project_root / "datafiles" / "example_data.csv"

    with data_file.open("r") as f:
        csv_reader = csv.reader(f)
        for num_1, num_2, operation in csv_reader:
            c = Calculator(int(num_1), int(num_2))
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
