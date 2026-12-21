from hello_world.formater import (
    plain_text,
    plain_text_upper_case,
    plain_text_lower_case,
    format_to_json,
    format_to_xml,
    get_formatted,
    JSON,
    XML,
    PLAIN,
    PLAIN_UP,
    PLAIN_LO,
)
import unittest


class TestFormater(unittest.TestCase):
    def test_plain_text(self):
        self.assertEqual(plain_text("wwww", "EEEMSG"), "EEEMSG wwww")

    def test_plain_uppercase(self):
        r = plain_text_upper_case("wwww", "EEEMSG")
        name = r.split(" ")[0]
        msg = r.split(" ")[1]
        self.assertTrue(name.isupper())
        self.assertTrue(msg.isupper())

    def test_plain_lowercase(self):
        r = plain_text_lower_case("WWWW", "eeemsg")
        name = r.split(" ")[0]
        msg = r.split(" ")[1]
        self.assertTrue(name.islower())
        self.assertTrue(msg.islower())

    def test_format_to_json(self):
        self.assertEqual(
            format_to_json("Hello World!", "Radoslaw"),
            '{"imie": "Radoslaw", "msg": "Hello World!"}',
        )

    def test_format_to_xml(self):
        self.assertEqual(
            format_to_xml("Hello World!", "Radoslaw"),
            "<greetings><name>Radoslaw</name><msg>Hello World!</msg></greetings>",  # noqa
        )

    def test_get_formatted(self):
        self.assertEqual(get_formatted("msg", "name", PLAIN), "name msg")
        self.assertEqual(get_formatted("msg", "name", PLAIN_UP), "NAME MSG")
        self.assertEqual(get_formatted("MSG", "NAME", PLAIN_LO), "name msg")
        self.assertEqual(
            get_formatted("msg", "name", JSON),
            '{"imie": "name", "msg": "msg"}',
        )
        self.assertEqual(
            get_formatted("msg", "name", XML),
            "<greetings><name>name</name><msg>msg</msg></greetings>",
        )
