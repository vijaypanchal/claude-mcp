class CliApp:
    def __init__(self, chat):
        self.chat = chat

    async def initialize(self):
        return None

    async def run(self):
        await self.chat.run()
