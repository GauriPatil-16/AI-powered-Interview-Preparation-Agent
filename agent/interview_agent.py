from agent.llm import get_llm_client
from agent.prompts import INTERVIEW_PROMPT

def generate_interview_prep(skills, domain, difficulty):
    """Formats the prompt, invokes the LLM client, and returns the text response."""
    llm = get_llm_client()
    
    formatted_prompt = INTERVIEW_PROMPT.format(
        skills=skills,
        domain=domain,
        difficulty=difficulty
    )
    
    response = llm.invoke(formatted_prompt)
    return response.content