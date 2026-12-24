"""付梓算子行为测试。"""

import unittest
from fuzi.core import FuziPress, FuziError


class TestFuzi(unittest.TestCase):
    def setUp(self):
        self.p = FuziPress()

    def test_publish_receipt(self):
        r = self.p.publish("文章一篇", "坊间")
        self.assertEqual(r["no"], 0)
        self.assertEqual(len(r["digest"]), 64)
        self.assertEqual(self.p.receipt(0)["channel"], "坊间")

    def test_same_content_same_channel_dedup(self):
        self.p.publish("文章一篇", "坊间")
        with self.assertRaisesRegex(FuziError, "不重发"):
            self.p.publish(" 文章一篇 ", "坊间")

    def test_same_content_other_channel_ok(self):
        self.p.publish("文章一篇", "坊间")
        r = self.p.publish("文章一篇", "邸报")
        self.assertEqual(r["no"], 1)

    def test_published_query(self):
        self.p.publish("甲文", "坊间")
        self.assertTrue(self.p.published("甲文", "坊间"))
        self.assertFalse(self.p.published("甲文", "邸报"))

    def test_empty_rejected(self):
        with self.assertRaises(FuziError):
            self.p.publish(" ", "坊间")
        with self.assertRaises(FuziError):
            self.p.publish("甲文", "  ")


if __name__ == "__main__":
    unittest.main()
