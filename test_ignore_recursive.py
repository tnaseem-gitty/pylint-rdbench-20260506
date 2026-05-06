import sys
from pylint.lint import Run
from pylint.reporters.base_reporter import BaseReporter

class TestReporter(BaseReporter):
    def __init__(self):
        super().__init__()
        self.messages = []
        self.path_strip_prefix = ''

    def handle_message(self, msg):
        self.messages.append(msg)
        print(f"Message: {msg}")

    def on_set_current_module(self, module, filepath):
        print(f"Checking file: {filepath}")

    def _display(self, layout):
        pass

args = [
    '--recursive=y',
    '--ignore=.a',
    'test_ignore'
]

reporter = TestReporter()
Run(args, reporter=reporter, exit=False)
print(f"Number of messages: {len(reporter.messages)}")
