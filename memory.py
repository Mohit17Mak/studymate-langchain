from typing import List

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage


class ConversationMemory:
    def __init__(self, max_messages: int = 12):
        self._messages: List[BaseMessage] = []
        self.max_messages = max_messages

    def add_user_message(self, message: str) -> None:
        self._messages.append(HumanMessage(content=message))

    def add_ai_message(self, message: str) -> None:
        self._messages.append(AIMessage(content=message))

    def get_messages(self) -> List[BaseMessage]:
        if self.max_messages <= 0:
            return []
        return list(self._messages[-self.max_messages :])

    def clear(self) -> None:
        self._messages.clear()

    def message_count(self) -> int:
        return len(self._messages)
