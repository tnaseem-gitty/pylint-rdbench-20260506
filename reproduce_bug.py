import sys
import runpy
from pylint import modify_sys_path

sys.path.insert(0, "something")

print("Initial sys.path:", sys.path)

modify_sys_path()

print("After modify_sys_path:", sys.path)

runpy.run_module('pylint', run_name="__main__", alter_sys=True)

print("Final sys.path:", sys.path)
print("Script completed successfully, no errors.")
