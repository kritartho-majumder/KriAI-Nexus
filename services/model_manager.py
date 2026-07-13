class ModelManager:

    def __init__(self):

        self.models = {

            "chat": "qwen/qwen3-next-80b-a3b-instruct:free",

            "vision": "google/gemini-2.5-flash",

            "reasoning": "qwen/qwen3-next-80b-a3b-instruct:free",

            "coding": "qwen/qwen3-next-80b-a3b-instruct:free"
        }


    def get_model(self, task):

        return self.models.get(
            task,
            self.models["chat"]
        )


    def set_model(self, task, model):

        self.models[task] = model


model_manager = ModelManager()