class ModelManager:

    def __init__(self):

        self.models = {

            "chat": "openai/gpt-chat-latest",

            "vision": "google/gemini-2.5-flash",

            "reasoning": "openai/gpt-chat-latest",

            "coding": "openai/gpt-chat-latest"
        }


    def get_model(self, task):

        return self.models.get(
            task,
            self.models["chat"]
        )


    def set_model(self, task, model):

        self.models[task] = model


model_manager = ModelManager()