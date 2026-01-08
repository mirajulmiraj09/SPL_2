import google.generativeai as genai
from django.conf import settings
from google.api_core import exceptions as gcloud_exceptions
from rest_framework.exceptions import Throttled, APIException
import logging

logger = logging.getLogger(__name__)

# configure API key
genai.configure(api_key=getattr(settings, 'GEMINI_API_KEY', None))


def _choose_model_name():
    """Choose a model name from settings or available models that support generateContent.

    Returns a model name in the format expected by GenerativeModel (e.g. 'models/gemini-1.5').
    """
    # prefer explicit setting
    configured = getattr(settings, 'GEMINI_MODEL', None)
    if configured:
        return configured

    # try to discover an available gemini model that supports generateContent
    try:
        for m in genai.list_models():
            # model object in this SDK exposes .name and .supported_generation_methods
            name = getattr(m, 'name', '')
            methods = getattr(m, 'supported_generation_methods', []) or []
            if 'generateContent' in methods and 'gemini' in name.lower():
                return name
    except Exception:
        # fall through to default
        pass

    # safe default used by this SDK
    return 'models/gemini-1.5'


model = genai.GenerativeModel(_choose_model_name())


def generate_mcq(context, difficulty):
    prompt = f"""
    Create ONE MCQ question.

    Context:
    {context}

    Difficulty: {difficulty}

    Format strictly:
    Question:
    A)
    B)
    C)
    D)
    Correct Answer:
    """

    try:
        response = model.generate_content(prompt)
    except gcloud_exceptions.ResourceExhausted as e:
        # quota exceeded -> log and return a local fallback question
        logger.warning("Gemini quota exceeded; using local fallback for MCQ: %s", e)
        return _fallback_mcq(context, difficulty)
    except Exception as e:
        raise APIException(detail=("LLM generation failed: " + str(e)))

    return getattr(response, 'text', str(response))


def generate_descriptive(context, difficulty):
    prompt = f"""
    Create ONE descriptive question.

    Context:
    {context}

    Difficulty: {difficulty}

    Also give a short expected answer.
    """

    try:
        response = model.generate_content(prompt)
    except gcloud_exceptions.ResourceExhausted as e:
        logger.warning("Gemini quota exceeded; using local fallback for descriptive: %s", e)
        return _fallback_descriptive(context, difficulty)
    except Exception as e:
        raise APIException(detail=("LLM generation failed: " + str(e)))

    return getattr(response, 'text', str(response))


def _short_context(context, max_chars=200):
    if not context:
        return ""
    text = context.strip()
    if len(text) <= max_chars:
        return text
    # try to cut at sentence boundary
    for sep in (". ", "? ", "! "):
        parts = text.split(sep)
        if parts:
            candidate = parts[0].strip()
            if candidate:
                return (candidate + sep.strip())[:max_chars]
    return text[:max_chars]


def _fallback_mcq(context, difficulty):
    """Create a simple MCQ fallback using the context."""
    short = _short_context(context)
    if short:
        question = f"Based on the following context, answer the question:\n{short}\nWhat is the main idea?"
    else:
        question = "Write one MCQ question about the course material."

    # simple placeholder options
    options = ["A) Option 1", "B) Option 2", "C) Option 3", "D) Option 4"]
    return question + "\n" + "\n".join(options) + "\nCorrect Answer: A"


def _fallback_descriptive(context, difficulty):
    """Create a simple descriptive question fallback."""
    short = _short_context(context)
    if short:
        return f"Describe in brief:\n{short}\n\nExpected short answer: (provide a concise explanation here)"
    return "Provide a short descriptive question and its expected answer."
