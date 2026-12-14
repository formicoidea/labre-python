import json
import unittest
from unittest.mock import Mock, patch

from labre_client import LabreClient, LabreError


class ClientTest(unittest.TestCase):
    def setUp(self):
        factory = patch("labre_client.transport.HTTPSConnection")
        self.addCleanup(factory.stop)
        self.factory = factory.start()
        self.http = self.factory.return_value
        self.refresh = Mock(return_value="second")
        self.client = LabreClient(base_url="https://labre.test", token="first",
                                  timeout=4, refresh=self.refresh)

    def replies(self, *pairs):
        self.http.getresponse.side_effect = [
            Mock(status=status, **{"read.return_value": json.dumps(data),
                                   "getheader.return_value": "60"})
            for status, data in pairs
        ]

    def test_query(self):
        self.replies((200, {}), (200, {}))
        self.client.list_library({"tag": ["a", "b"]})
        self.assertEqual(self.http.request.call_args.args[1], "/v1/library?tag=a&tag=b")
        self.client.search({"q": "a b", "title_only": False})
        self.assertEqual(self.http.request.call_args.args[1], "/v1/search?q=a+b&title_only=false")

    def test_nested_paths_and_source_cursors(self):
        self.replies((200, {}), (200, {}), (200, {"nextCursor": "next ?+/="}), (200, {}))
        self.client.get_workspace_user("a/b", "u?1")
        self.assertEqual(self.http.request.call_args.args[1], "/v1/workspaces/a%2Fb/users/u%3F1")
        self.client.read_block("page", "b/#")
        self.assertEqual(self.http.request.call_args.args[1], "/v1/pages/page/blocks/b%2F%23")
        with self.assertRaises(ValueError):
            self.client.read_block("page", "..")
        batches = list(self.client.iter_query_source("s", {"baseId": "b", "limit": 1}))
        self.assertEqual(len(batches), 2)
        _, path, body, _ = self.http.request.call_args.args
        self.assertEqual(path, "/v1/sources/s/query")
        self.assertEqual(json.loads(body), {"baseId": "b", "limit": 1, "cursor": "next ?+/="})

    def test_pages(self):
        self.replies((200, {"nextCursor": "a/+"}), (200, {}))
        params = {"limit": 1}
        self.assertEqual(len(list(self.client.iter_query_base("a/b", params))), 2)
        method, path, body, headers = self.http.request.call_args.args
        self.assertEqual((method, path), ("POST", "/v1/bases/a%2Fb/query"))
        self.assertEqual(headers["Authorization"], "Bearer first")
        self.assertEqual(json.loads(body), {"limit": 1, "cursor": "a/+"})
        self.assertEqual(params, {"limit": 1})

    def test_refresh_and_quota(self):
        self.replies((401, {}), (401, {}), (429, {"error": "rate_limited",
                      "reason": "busy", "row": 2, "message": "Wait"}))
        with self.assertRaises(LabreError) as first:
            self.client.restore_page("x")
        self.assertEqual(first.exception.status, 401)
        self.refresh.assert_called_once_with()
        self.assertEqual(self.http.request.call_args.args[2], b"{}")
        self.assertEqual(self.http.request.call_args.args[3]["Authorization"], "Bearer second")
        with self.assertRaises(LabreError) as quota:
            self.client.search()
        e = quota.exception
        self.assertEqual((e.status, e.code, e.reason, e.row, str(e), e.retry_after),
                         (429, "rate_limited", "busy", 2, "Wait", "60"))
        self.assertEqual(self.http.request.call_count, 3)

    def test_redirect(self):
        for url in ("http://example.org", "https://user@example.org", "https://example.org/v1"):
            with self.assertRaises(ValueError):
                LabreClient(base_url=url, token="first")
        with self.assertRaises(ValueError):
            self.client.read_page("..")
        self.replies((307, {}))
        with self.assertRaises(LabreError) as error:
            self.client.search()
        self.assertEqual(error.exception.status, 307)
        self.http.request.assert_called_once()

    def test_timeout(self):
        self.http.request.side_effect = TimeoutError()
        with self.assertRaises(LabreError) as error:
            self.client.search()
        self.assertEqual(error.exception.code, "timeout")
        self.factory.assert_called_once_with("labre.test", None, timeout=4)
