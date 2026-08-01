from app.cache.context_cache import context_cache
from app.llm.llm_client import llm_client


class ChatService:

    def chat(self, question: str):

        context = context_cache.get_context()

        answer = llm_client.generate_response(
            context=context,
            question=question
        )

        return answer


chat_service = ChatService()