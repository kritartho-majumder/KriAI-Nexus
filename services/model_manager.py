from services.settings_manager import settings
class ModelManager:

    def __init__(self):

        self.models = {

            "chat": "openai/gpt-oss-20b:free",

            "vision": "google/gemma-4-31b-it:free",

            "reasoning": "openai/gpt-oss-120b:free",

            "coding": "qwen/qwen3-coder:free"
        }


    def get_model(self, task):

        if task == "chat":
            return settings.get("chat_model")

        if task == "vision":
            return settings.get("vision_model")

        if task == "reasoning":
            return settings.get("reasoning_model")

        if task == "coding":
            return settings.get("coding_model")

        return settings.get("chat_model")


    def set_model(self, task, model):

        self.models[task] = model


model_manager = ModelManager()