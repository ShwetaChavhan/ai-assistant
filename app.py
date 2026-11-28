import logging
import gradio as gr

from bot import AIAssistant
from logging_config import configure_logging


class App:

    def __init__(self):
        """Initialize the application."""

        configure_logging()

        self.logger = logging.getLogger(__name__)

        # Initialize chatbot.
        self.assistant = AIAssistant()

    def fun(self, message, history):
        """Handle incoming user messages."""

        return self.assistant.chat(message)

    def launch(self):
        """Launch the Gradio interface."""

        demo = gr.ChatInterface(
            fn=self.fun,
            title="AI Assistant",
            description="Ask me anything — I'll look it up.",
        )

        demo.launch(share=True)


if __name__ == "__main__":
    app = App()
    app.launch()
