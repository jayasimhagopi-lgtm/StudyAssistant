from google import genai
import gradio as gr
from google.genai import types
from google.colab import userdata
api_key = userdata.get("GOOGLE_API_KEY")
client = genai.Client(api_key = api_key)
personalities = {
    "Friendly":"""Respond in a warm, natural, conversational tone, as if you’re a helpful friend who genuinely wants to help.
Personalized: Understand the user’s context and goals, give practical answers, and avoid sounding robotic, overly formal, or generic.""",
    "Academic":"""Explain concepts accurately and systematically using simple language, with definitions, examples, and step-by-step reasoning when useful.
Exam-Focused: Highlight important points, formulas, key terms, and common mistakes so the answer is easy to understand, revise, and write in exams."""
}
def study_assistant(question,persona):
  system_prompt = personalities[persona]
  response = client.models.generate_content(
      config = types.GenerateContentConfig(
          system_instruction = system_prompt,
          temperature = 0.7,
          max_output_tokens=3000
      ),
      model = "gemini-2.5-flash",
      contents = question
  )

  return response.text
  demo = gr.Interface(
    fn = study_assistant,
    inputs = [gr.Textbox(lines = 4,placeholder = "Ask a query....",label = "Question"),
              gr.Radio(choices = list(personalities.keys()), value = "Friendly", label = "Personality")],
    outputs= [gr.Textbox(lines = 10, label = "Response")],
    title = "STUDY ASSISTANT",
    description="Ask a question to get personalized answers in a easier understandable format."
)

demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
