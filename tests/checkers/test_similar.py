import astroid
from pylint.checkers import similar
from pylint.testutils import CheckerTestCase, Message
from unittest.mock import Mock

class TestSimilarChecker(CheckerTestCase):
    CHECKER_CLASS = similar.SimilarChecker

    def setUp(self):
        super().setUp()
        self.linter = Mock()
        self.linter.current_name = 'test_file'
        self.checker.linter = self.linter

    def test_min_similarity_lines_zero(self):
        # Create a file with duplicate code
        file_content = """
def func1():
    print("Hello")
    print("World")

def func2():
    print("Hello")
    print("World")
"""
        temp_file = self.create_temp_file(file_content)
        
        # Configure the checker with min-similarity-lines set to 0
        self.checker.set_option('min-similarity-lines', 0)
        
        # Process the file
        module = astroid.parse(file_content, path=temp_file)
        self.checker.process_module(module)
        
        # Check that no messages were emitted
        with self.assertNoMessages():
            self.checker.close()

    def create_temp_file(self, content):
        # Helper method to create a temporary file
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as temp:
            temp.write(content)
            return temp.name
