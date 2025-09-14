import os
import google.generativeai as genai
from dotenv import load_dotenv
import re

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Create the model
model = genai.GenerativeModel('gemini-2.5-pro')

def check_objective_answer(answer, sample_answer):
  """
  Checks an objective answer.

  Args:
    answer: The user's answer.
    sample_answer: The correct answer.

  Returns:
    A tuple of (score, note).
  """
  if answer.lower().strip() == sample_answer.lower().strip():
    return (1, "Correct")
  else:
    return (0, "Incorrect")

def llm_score_open_answer(answer, sample_answer, rubric):
  """
  Evaluates an open-ended answer using a generative model.

  Args:
    answer: The user's answer.
    sample_answer: The sample answer.
    rubric: The rubric for evaluation.

  Returns:
    A tuple of (score, note).
  """
  prompt = f"Please evaluate the following answer based on the provided sample answer and rubric. Return your response as 'score | note', where score is a float between 0 and 1.\n\nAnswer: {answer}\n\nSample Answer: {sample_answer}\n\nRubric: {rubric}"
  
  try:
    response = model.generate_content(prompt)
    text_response = response.text
    
    # Parse the response to extract score and note
    parts = text_response.split('|', 1)
    if len(parts) == 2:
      score_str, note = parts
      score = float(score_str.strip())
      return (score, note.strip())
    else:
      # Fallback if the model doesn't return the expected format
      return (0.5, text_response)
      
  except Exception as e:
    print(f"Error during LLM evaluation: {e}")
    return (0.0, "Error evaluating answer.")