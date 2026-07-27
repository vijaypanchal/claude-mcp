import unittest

from core.cli_chat import CliChat


class DummyToolResult:
    def __init__(self, text):
        self.content = [type("Block", (), {"text": text})()]


class DummyDocClient:
    def __init__(self):
        self.calls = []

    async def list_tools(self):
        return [{"name": "list_documents"}]

    async def call_tool(self, tool_name, tool_input):
        self.calls.append((tool_name, tool_input))
        return DummyToolResult("documents: deposition.md, report.pdf")


class CliChatTests(unittest.IsolatedAsyncioTestCase):
    async def test_tool_command_uses_mcp_client(self):
        doc_client = DummyDocClient()
        chat = CliChat(doc_client=doc_client, clients={}, claude_service=None)

        response = await chat.handle_message("/tool list_documents {}")

        self.assertEqual(response, "documents: deposition.md, report.pdf")
        self.assertEqual(doc_client.calls[0][0], "list_documents")


if __name__ == "__main__":
    unittest.main()
