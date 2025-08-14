# ai_service.py
# This module will abstract the AI model interaction.

# import openai

class AIService:
    """
    A service class to interact with an AI model for generating responses.
    This is designed to be swappable with different AI providers.
    """
    def __init__(self, api_key=None, model="text-davinci-003"):
        # if api_key:
        #     openai.api_key = api_key
        # self.model = model
        print("AIService initialized (mock).")

    def generate_response(self, prompt, context):
        """
        Generates a response using the AI model.

        Args:
            prompt (str): The user's email content.
            context (str): The context retrieved from the RAG.

        Returns:
            str: The generated response.
        """
        # full_prompt = f"Context: {context}\n\nEmail: {prompt}\n\nResponse:"
        # response = openai.Completion.create(
        #     engine=self.model,
        #     prompt=full_prompt,
        #     max_tokens=150
        # )
        # return response.choices[0].text.strip()
        print("generate_response not implemented yet.")
        return f"This is a mock response for the email: '{prompt[:50]}...'"

def get_ai_service(api_key=None):
    """
    Factory function to get an instance of the AI service.
    """
    return AIService(api_key=api_key)
