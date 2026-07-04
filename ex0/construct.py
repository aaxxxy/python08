import sys
import os

def main() -> None:
    if sys.prefix == sys.base_prefix:
        print("MATRIX STATUS: You're still plugged in")
        print()
        print(f"Current Python: {sys.executable}")
        print("Virtual Envirnoment: None detected")
        print()
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print()
        print(
            "To enter the construct, run: \n"
            "python -m venv matrix_env\n"
            "source matrix_env/bin/activate # On Unix\n"
            "matrix_env\\Scripts\\activate # On Windows"
        )
        print()
        print("Then run this program again.")
    else:
        print("MATRIX STATUS:  Welcome to the construct")
        print()
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Envirnoment: {os.path.basename(sys.prefix)}")
        print(f"Envirnoment Path: {sys.prefix}")
        print()
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print()



if __name__ == "__main__":
    main()
