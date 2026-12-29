import unittest

from converter import convert


class ConverterTests(unittest.TestCase):
    def test_headings(self):
        self.assertEqual(convert("# Title"), "<h1>Title</h1>")
        self.assertEqual(convert("###### Small"), "<h6>Small</h6>")

    def test_hash_without_a_space_is_a_paragraph(self):
        self.assertEqual(convert("#hashtag"), "<p>#hashtag</p>")
        self.assertEqual(convert("####### seven"), "<p>####### seven</p>")

    def test_list_is_closed_before_a_paragraph(self):
        self.assertEqual(convert("- a\ntext"), "<ul>\n  <li>a</li>\n</ul>\n<p>text</p>")


if __name__ == "__main__":
    unittest.main()
