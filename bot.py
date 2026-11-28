# Dependencies
import os
import logging
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from openai import (
    APIConnectionError,
    APIError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)

logger = logging.getLogger(__name__)


class ChatbotError(Exception):
    """Raised when the chatbot cannot process a request."""

class AIAssistant:
    """Handles model initialization and chatbot conversations."""

    def __init__(self):
        """Load configuration and initialize the LLM chain."""

        load_dotenv()

        api_key = os.getenv("OPENAI_API_KEY")
        model_name = os.getenv("OPENAI_MODEL")
        base_url = os.getenv("OPENAI_BASE_URL")

        # Validate required environment variables.
        if not api_key:
            raise ValueError("OPENAI_API_KEY is not configured.")

        if not model_name:
            raise ValueError("OPENAI_MODEL is not configured.")

        logger.info("Initializing chatbot model: %s", model_name)

        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                "You are a friendly and helpful assistant."
                "Answer users questions clearly."
            ),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{question}"),
        ])

        self.model = ChatOpenAI(
            api_key=api_key,
            base_url=base_url,
            model=model_name,
            temperature=1,
            timeout=30,
            max_retries=2,
        )

        self.chain = self.prompt | self.model
        
        # Store history
        self.history = []

        logger.info("Chatbot initialized successfully.")


    def chat(self, question: str) -> str:        

        try:
                response = self.chain.invoke({
                "history": self.history,
                "question": question
                })

                answer = response.content

                self.history.append(HumanMessage(content=question))
                self.history.append(AIMessage(content=answer))

                return answer

        except (AuthenticationError, RateLimitError) as exc:
                logger.error("LLM authentication or rate-limit error: %s", type(exc).__name__)
                raise ChatbotError("The chatbot service is temporarily unavailable.") from exc

        except (APIConnectionError, APITimeoutError) as exc:
                logger.error("LLM connection error: %s",type(exc).__name__)
                raise ChatbotError("Unable to connect to the chatbot service. Please try again.") from exc

        except APIError as exc:
            logger.error("LLM API error: %s", type(exc).__name__)
            raise ChatbotError("An error occurred while generating your response.") from exc

        except ChatbotError:
                raise

        except Exception:
                logger.exception("Unexpected error while processing chat request.")
                raise ChatbotError("Something went wrong. Please try again later.") from None