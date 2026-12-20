import string
import unittest
from xml.etree import ElementTree
from bubble import render


class LetterTests(unittest.TestCase):
    def test_alphabet(self):
        root = ElementTree.fromstring(render(string.ascii_lowercase))
        self.assertEqual(len(root.findall(".//{*}path")), 52)
        self.assertEqual(root[0].text, string.ascii_uppercase)

    def test_spacing(self):
        root = ElementTree.fromstring(render(" A B ", 3))
        self.assertEqual(root.attrib["viewBox"], "0 0 37 18")
        self.assertEqual(root[-1].attrib["transform"], "translate(28 4)")

    def test_rejected_input(self):
        for word in (" ", "<svg>", "123", "ß"):
            with self.assertRaises(ValueError):
                render(word)
        with self.assertRaises(ValueError):
            render("A", -1)
