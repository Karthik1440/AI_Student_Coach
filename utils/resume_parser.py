from pypdf import PdfReader
import io

def extract_resume_text(uploaded_file):
    """Extract text from uploaded PDF resume"""
    try:
        if uploaded_file.type == "application/pdf":
            pdf_reader = PdfReader(io.BytesIO(uploaded_file.getbuffer()))
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text
        else:
            return "Please upload a PDF file"
    except Exception as e:
        return f"Error parsing resume: {str(e)}"

def generate_resume_questions(resume_text, gemini_api_key):
    """Generate interview questions based on resume"""
    from models.llm import generate_response
    
    prompt = f"""
    Based on this resume, generate 5 technical interview questions relevant to the skills and experience:
    
    Resume:
    {resume_text}
    
    Format as numbered list with clear questions.
    """
    
    return generate_response(prompt, gemini_api_key)