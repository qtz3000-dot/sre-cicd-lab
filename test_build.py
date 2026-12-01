import unittest

from build import read_status, render_page


class StatusPageTests(unittest.TestCase):
    def test_service_name_is_present(self):
        service = read_status().get("service")
        self.assertIsInstance(service, str)
        self.assertTrue(service.strip(), "status.json 需要填写服务名")

    def test_status_is_supported(self):
        self.assertIn(read_status().get("status"), ("运行正常", "维护中"))

    def test_page_shows_status_and_full_commit(self):
        commit = "0123456789abcdef0123456789abcdef01234567"
        page = render_page("订单 API", "维护中", commit)
        self.assertIn("<h1>订单 API</h1>", page)
        self.assertIn("<strong>维护中</strong>", page)
        self.assertIn(f"<code>{commit}</code>", page)

    def test_service_name_is_escaped(self):
        page = render_page("订单 <API>", "运行正常", "local")
        self.assertIn("订单 &lt;API&gt;", page)
        self.assertNotIn("订单 <API>", page)
