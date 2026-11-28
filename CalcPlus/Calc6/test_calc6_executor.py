"""과제 #2를 구현할 때 활성화할 테스트 뼈대."""
import unittest

from calc6_ast import build_program
from calc6_executor import Executor, MainFunctionError, execute_source


@unittest.skip('과제 #2 구현 시 skip을 제거하고 TODO를 완성한다')
class MainExecutorTest(unittest.TestCase):
    def test_find_one_main_among_functions(self):
        program = build_program('func helper() {} func main() {}')
        self.assertEqual(Executor().find_main(program).name, 'main')

    def test_missing_main_is_an_error(self):
        with self.assertRaises(MainFunctionError):
            Executor().execute(build_program('func helper() {}'))

    def test_duplicate_main_is_an_error(self):
        with self.assertRaises(MainFunctionError):
            Executor().execute(build_program('func main() {} func main() {}'))

    def test_empty_main_runs(self):
        self.assertIsNone(execute_source('func main() {}'))

    def test_int_main_returns_expression(self):
        self.assertEqual(execute_source('func int main() { return 2 + 3; }'), 5)

    def test_return_stops_following_statements(self):
        self.assertEqual(execute_source('func int main() { return 1; return 2; }'), 1)


if __name__ == '__main__':
    unittest.main()
