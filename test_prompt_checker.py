import unittest
from prompt_checker import check_template


class CheckerTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check_template('Hello {{name}}', {'name': 'A'}),
                         {'missing': [], 'unused': [], 'invalid': []})

    def test_korean_and_missing(self):
        result = check_template('{{이름}} {{언어}}', {'이름': 'Kim'})
        self.assertEqual(result['missing'], ['언어'])

    def test_unused(self):
        self.assertEqual(check_template('{{x}}', {'x': 1, 'y': 2})['unused'], ['y'])

    def test_invalid(self):
        for template in ('{{a-b}}', '{{name', '{{{x}}}', '{{}}'):
            with self.subTest(template=template):
                self.assertTrue(check_template(template, {})['invalid'])


if __name__ == '__main__':
    unittest.main()
