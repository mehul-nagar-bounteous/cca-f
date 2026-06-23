from dotenv import load_dotenv
import chatExercise

load_dotenv()

from anthropic import Anthropic

client = Anthropic()
model = "claude-sonnet-4-6"
max_tokens = 1000

chatExercise.exerciseStructuredOutput(client, model, max_tokens)