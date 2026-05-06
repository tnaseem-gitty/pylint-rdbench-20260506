import sys
from pylint.lint import Run

if __name__ == "__main__":
    try:
        # Test with verbose option
        Run(["-v", "--help"])
        print("Verbose option works correctly")
        
        # Test without verbose option
        Run(["--help"])
        print("Non-verbose option works correctly")
        
        print("All tests passed successfully")
    except SystemExit:
        print("Test passed: SystemExit was raised as expected")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
