class ModelManager:

    def __init__(self):

        self.models = {

            "chat": "openai/gpt-oss-20b:free",

            "vision": "google/gemma-4-31b-it:free",

            "reasoning": "openai/gpt-oss-120b:free",

            "coding": "qwen/qwen3-coder:free"
        }


    def get_model(self, task):

        return self.models.get(
            task,
            self.models["chat"]
        )


    def set_model(self, task, model):

        self.models[task] = model


model_manager = ModelManager()