import os
import sys
from enum import Enum
from typing import List
import json
import pyperclip
from io import BytesIO

try:
    from docx import Document
except ImportError:
    Document = None

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
except ImportError:
    SimpleDocTemplate = None


MODEL_NAME = "gemini-2.5-flash"

FORMAT_OPTIONS = [
    "Twitter thread",
    "LinkedIn post",
    "Quiz (MCQs)",
    "Instagram carousel script",
    "Short video script",
    "Blog summary",
    "Email newsletter",
]


class Tone(Enum):
    PROFESSIONAL = "Professional"
    CASUAL = "Casual"
    HUMOROUS = "Humorous"
    GEN_Z = "Gen Z"
    MOTIVATIONAL = "Motivational"
    PERSUASIVE = "Persuasive"


class Audience(Enum):
    STUDENTS = "Students"
    PROFESSIONALS = "Professionals"
    BEGINNERS = "Beginners"
    CONTENT_CREATORS = "Content Creators"
    ENTREPRENEURS = "Entrepreneurs"


class CopyOption(Enum):
    COPY_TEXT = "Copy Text"
    COPY_WITH_FORMATTING = "Copy with Formatting"
    COPY_AS_MARKDOWN = "Copy as Markdown"


class DownloadOption(Enum):
    DOWNLOAD_TXT = "Download as TXT"
    DOWNLOAD_PDF = "Download as PDF"
    DOWNLOAD_DOCX = "Download as DOCX"


def build_prompt(content: str, output_format: str, tone: Tone, audience: Audience) -> str:
    return f"""
You are a content repurposing assistant.

Transform the user's source content into this target format: {output_format}

Tone: {tone.value}
Target Audience: {audience.value}

Requirements:
- Preserve the core meaning and factual accuracy.
- Optimize structure, tone, and style for the requested format.
- Use the specified tone ({tone.value}) and tailor content for {audience.value}.
- Make the output ready to publish or use with minimal editing.
- Do not mention these instructions.

Source content:
{content.strip()}
""".strip()


def generate_with_gemini(
    content: str, 
    output_format: str, 
    tone: Tone,
    audience: Audience,
    api_key: str | None = None,
    num_variations: int = 3
) -> List[str]:
    if not content.strip():
        raise ValueError("Content input cannot be empty.")

    key = (api_key or os.getenv("GEMINI_API_KEY") or "AIzaSyDrODc811DYQITksQ-8zRLg-URPR8VNwug").strip()
    if not key:
        raise ValueError("Set GEMINI_API_KEY or enter an API key in the UI.")

    try:
        from google import genai
    except ImportError as exc:
        raise RuntimeError(
            "Missing dependency: install packages from requirements.txt before running the app."
        ) from exc

    results = []
    for i in range(num_variations):
        prompt = build_prompt(content, output_format, tone, audience)
        if i > 0:
            prompt += f"\n\nVariation #{i + 1}: Provide a different take on this, with fresh angles and different structure."
        
        client = genai.Client(api_key=key)
        response = client.models.generate_content(model=MODEL_NAME, contents=prompt)

        text = getattr(response, "text", None)
        if text:
            results.append(text.strip())
        else:
            results.append(f"[Variation {i + 1}: Failed to generate]")

    if not results:
        raise RuntimeError("Gemini returned empty response.")
    
    return results


def copy_to_clipboard(text: str, copy_type: CopyOption) -> str:
    """Copy text to clipboard in specified format."""
    try:
        if copy_type == CopyOption.COPY_TEXT:
            pyperclip.copy(text)
            return "Text copied to clipboard!"
        elif copy_type == CopyOption.COPY_WITH_FORMATTING:
            pyperclip.copy(text)
            return "Text copied to clipboard (with formatting)!"
        elif copy_type == CopyOption.COPY_AS_MARKDOWN:
            markdown_text = f"```\n{text}\n```"
            pyperclip.copy(markdown_text)
            return "Markdown copied to clipboard!"
    except Exception as e:
        return f"Failed to copy: {str(e)}"


def generate_pdf(text: str, filename: str = "output.pdf") -> bool:
    """Generate PDF file from text."""
    if not SimpleDocTemplate:
        raise RuntimeError("reportlab not installed. Install it with: pip install reportlab")
    
    try:
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        
        styles = getSampleStyleSheet()
        style = ParagraphStyle(
            'CustomStyle',
            parent=styles['Normal'],
            fontSize=11,
            leading=14,
        )
        
        paragraphs = []
        for line in text.split('\n'):
            if line.strip():
                paragraphs.append(Paragraph(line, style))
            else:
                paragraphs.append(Spacer(1, 12))
        
        doc.build(paragraphs)
        buffer.seek(0)
        
        with open(filename, 'wb') as f:
            f.write(buffer.getvalue())
        
        return True
    except Exception as e:
        raise RuntimeError(f"Failed to generate PDF: {str(e)}")


def generate_docx(text: str, filename: str = "output.docx") -> bool:
    """Generate DOCX file from text."""
    if not Document:
        raise RuntimeError("python-docx not installed. Install it with: pip install python-docx")
    
    try:
        doc = Document()
        doc.add_paragraph(text)
        doc.save(filename)
        return True
    except Exception as e:
        raise RuntimeError(f"Failed to generate DOCX: {str(e)}")


def save_to_file(text: str, filename: str, file_type: DownloadOption) -> bool:
    """Save text to file based on download option."""
    try:
        if file_type == DownloadOption.DOWNLOAD_TXT:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(text)
            return True
        elif file_type == DownloadOption.DOWNLOAD_PDF:
            return generate_pdf(text, filename)
        elif file_type == DownloadOption.DOWNLOAD_DOCX:
            return generate_docx(text, filename)
    except Exception as e:
        raise RuntimeError(f"Failed to save file: {str(e)}")



def is_streamlit_runtime() -> bool:
    return bool(os.environ.get("STREAMLIT_SERVER_PORT")) or any(
        module.startswith("streamlit") for module in sys.modules
    )


def run_streamlit() -> None:
    import streamlit as st

    if "generated_outputs" not in st.session_state:
        st.session_state.generated_outputs = []
    if "current_selection" not in st.session_state:
        st.session_state.current_selection = 0

    st.set_page_config(page_title="Content Repurposer Pro", layout="wide")
    st.title("📝 Content Repurposer Pro")
    st.caption("Transform content with AI-powered tone and audience optimization")

    # Sidebar configuration
    with st.sidebar:
        st.header("Settings")
        api_key = st.text_input(
            "Gemini API Key",
            value=os.getenv("GEMINI_API_KEY", ""),
            type="password",
        )
        
        st.divider()
        st.subheader("Content Options")
        output_format = st.selectbox("Target format", FORMAT_OPTIONS)
        tone = st.selectbox("Tone", [t.value for t in Tone])
        audience = st.selectbox("Audience", [a.value for a in Audience])

    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Input")
        content = st.text_area("Source content", height=300, placeholder="Paste your content here...")
        
    with col2:
        if st.button("🚀 Generate 3 Variations", use_container_width=True):
            if not content.strip():
                st.error("Please enter source content")
            else:
                try:
                    with st.spinner("Generating variations..."):
                        tone_enum = Tone[tone.upper().replace(" ", "_")]
                        audience_enum = Audience[audience.upper().replace(" ", "_")]
                        st.session_state.generated_outputs = generate_with_gemini(
                            content, output_format, tone_enum, audience_enum, api_key, num_variations=3
                        )
                        st.session_state.current_selection = 0
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    # Display variations
    if st.session_state.generated_outputs:
        st.divider()
        st.subheader("Generated Variations")
        
        # Create tabs for each variation
        tabs = st.tabs([f"Variation {i+1}" for i in range(len(st.session_state.generated_outputs))])
        
        for idx, tab in enumerate(tabs):
            with tab:
                st.write(st.session_state.generated_outputs[idx])
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    if st.button(f"✅ Select Variation {idx+1}", use_container_width=True, key=f"select_{idx}"):
                        st.session_state.current_selection = idx
                        st.success(f"Variation {idx+1} selected!")
                
                with col2:
                    copy_option = st.selectbox(
                        "Copy format",
                        [c.value for c in CopyOption],
                        key=f"copy_{idx}"
                    )
                    if st.button("📋 Copy", use_container_width=True, key=f"copy_btn_{idx}"):
                        copy_enum = CopyOption[copy_option.upper().replace(" ", "_")]
                        msg = copy_to_clipboard(st.session_state.generated_outputs[idx], copy_enum)
                        st.success(msg)
                
                with col3:
                    download_option = st.selectbox(
                        "Download format",
                        [d.value for d in DownloadOption],
                        key=f"download_{idx}"
                    )
                    if st.download_button(
                        "📄 Download",
                        st.session_state.generated_outputs[idx],
                        file_name=f"output_{idx+1}.txt",
                        use_container_width=True,
                        key=f"download_btn_{idx}"
                    ):
                        st.success("Downloaded!")


if is_streamlit_runtime():
    run_streamlit()
elif __name__ == "__main__":
    print("Streamlit UI. Start with: streamlit run app.py")
