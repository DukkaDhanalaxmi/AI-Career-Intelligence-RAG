import os
from google import genai
from dotenv import load_dotenv

load_dotenv()


def _get_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY in .env")
    return genai.Client(api_key=api_key)


def generate_answer(user_query, retrieved_chunks, allow_general_knowledge=True):
    client = _get_client()
    context = "\n---\n".join([c["text"] for c in retrieved_chunks])

    mode_instruction = (
        "You may supplement missing details using general software engineering knowledge, "
        "but you MUST clearly label them under a separate 'General Knowledge (Outside Uploaded Docs)' section."
        if allow_general_knowledge
        else "Use ONLY the retrieved chunks. If something is missing, explicitly state that."
    )

    prompt = f"""
    You are an AI Career Intelligence Assistant.
    {mode_instruction}

    Structure your response with these headings when applicable:
    1. **From Uploaded Documents** (cite exact filenames/pages from the chunks; ignore generic email templates unless relevant)
    2. **General Knowledge (Outside Uploaded Docs)** (only if allowed above)
    3. **Practical Next Steps**

    [Retrieved Document Chunks]
    {context}

    [User Question]
    {user_query}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text