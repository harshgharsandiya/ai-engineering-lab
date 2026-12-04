from agents import Agent
from models import kilo_model

class MyAgent(Agent):
    def __init__(self, *args, **kwargs):

        kwargs.setdefault("model", kilo_model)

        super().__init__(*args, **kwargs)