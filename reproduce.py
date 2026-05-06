import subprocess

config_content = """
[tool.pylint.basic]
bad-names-rgxs = "(foo{1,3})"
"""

with open("pylintrc", "w") as config_file:
    config_file.write(config_content)

with open("foo.py", "w") as code_file:
    code_file.write("print('Hello, world!')")

result = subprocess.run(["pylint", "foo.py"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
