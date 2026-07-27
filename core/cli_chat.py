class CliChat:
    def __init__(self, doc_client=None, clients=None, claude_service=None):
        self.doc_client = doc_client
        self.clients = clients or {}
        self.claude_service = claude_service

    async def initialize(self):
        return None

    async def handle_message(self, prompt: str):
        if not prompt:
            return ""

        if prompt in {"/exit", "/quit"}:
            return "Goodbye!"

        if prompt.startswith("/tool"):
            parts = prompt.split()
            if len(parts) < 2:
                return "Usage: /tool <tool_name> <json_payload>"

            tool_name = parts[1]
            tool_input = {}
            if len(parts) > 2:
                try:
                    import json

                    tool_input = json.loads(" ".join(parts[2:]))
                except json.JSONDecodeError:
                    return "Invalid JSON payload"

            if self.doc_client is None:
                return "MCP client is not configured"

            result = await self.doc_client.call_tool(tool_name, tool_input)
            if not result:
                return "No response from MCP tool"

            texts = []
            for item in getattr(result, "content", []) or []:
                text = getattr(item, "text", None)
                if text:
                    texts.append(text)
            return "\n".join(texts) if texts else "No text returned"

        if self.claude_service is None:
            return "Claude service is not configured"

        try:
            return self.claude_service.complete(prompt)
        except Exception as exc:  # pragma: no cover - user-facing fallback
            return f"Claude request failed: {exc}"

    async def run(self):
        print("Type your message and press Enter. Type /exit to quit.")
        while True:
            try:
                prompt = input("You: ").strip()
            except EOFError:
                break

            if not prompt:
                continue

            response = await self.handle_message(prompt)
            if response in {"Goodbye!"}:
                print(response)
                break

            if response:
                print(f"Claude: {response}")
