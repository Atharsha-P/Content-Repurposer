import os
import sys
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk
from enum import Enum
from typing import List
import json
import pyperclip
from io import BytesIO
from datetime import datetime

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


class TkinterApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Content Repurposer Pro")
        self.root.geometry("1200x840")
        
        self.generated_outputs: List[str] = []
        self.current_selection = 0

        # Main frame
        main_frame = ttk.Frame(root, padding=12)
        main_frame.pack(fill="both", expand=True)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(7, weight=1)

        # API Key
        ttk.Label(main_frame, text="Gemini API Key").grid(row=0, column=0, sticky="w")
        self.api_key_var = tk.StringVar(value=os.getenv("GEMINI_API_KEY", ""))
        ttk.Entry(main_frame, textvariable=self.api_key_var, show="*").grid(
            row=1, column=0, sticky="ew", pady=(0, 10)
        )

        # Format, Tone, Audience
        selection_frame = ttk.Frame(main_frame)
        selection_frame.grid(row=2, column=0, sticky="ew", pady=(0, 10))
        selection_frame.columnconfigure((0, 1, 2), weight=1)

        ttk.Label(selection_frame, text="Target format").grid(row=0, column=0, sticky="w")
        self.format_var = tk.StringVar(value=FORMAT_OPTIONS[0])
        ttk.Combobox(
            selection_frame,
            textvariable=self.format_var,
            values=FORMAT_OPTIONS,
            state="readonly",
        ).grid(row=1, column=0, sticky="ew", padx=(0, 10))

        ttk.Label(selection_frame, text="Tone").grid(row=0, column=1, sticky="w")
        self.tone_var = tk.StringVar(value=Tone.PROFESSIONAL.value)
        ttk.Combobox(
            selection_frame,
            textvariable=self.tone_var,
            values=[t.value for t in Tone],
            state="readonly",
        ).grid(row=1, column=1, sticky="ew", padx=(0, 10))

        ttk.Label(selection_frame, text="Audience").grid(row=0, column=2, sticky="w")
        self.audience_var = tk.StringVar(value=Audience.PROFESSIONALS.value)
        ttk.Combobox(
            selection_frame,
            textvariable=self.audience_var,
            values=[a.value for a in Audience],
            state="readonly",
        ).grid(row=1, column=2, sticky="ew")

        # Input section
        ttk.Label(main_frame, text="Source content").grid(row=3, column=0, sticky="w")
        self.input_text = scrolledtext.ScrolledText(main_frame, wrap="word", height=10)
        self.input_text.grid(row=4, column=0, sticky="nsew", pady=(0, 10))

        # Generate button
        self.generate_button = ttk.Button(main_frame, text="🚀 Generate 3 Variations", command=self.start_generation)
        self.generate_button.grid(row=5, column=0, sticky="ew", pady=(0, 10))

        # Output section with tabs
        ttk.Label(main_frame, text="Generated Variations").grid(row=6, column=0, sticky="w")
        
        # Create notebook (tabbed interface)
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=7, column=0, sticky="nsew", pady=(0, 10))
        main_frame.rowconfigure(7, weight=1)
        
        self.output_tabs = []
        for i in range(3):
            tab_frame = ttk.Frame(self.notebook)
            self.notebook.add(tab_frame, text=f"Variation {i+1}")
            
            output_text = scrolledtext.ScrolledText(tab_frame, wrap="word")
            output_text.pack(fill="both", expand=True)
            self.output_tabs.append(output_text)

        # Action buttons frame
        action_frame = ttk.Frame(main_frame)
        action_frame.grid(row=8, column=0, sticky="ew")
        action_frame.columnconfigure((0, 1, 2, 3), weight=1)

        ttk.Button(action_frame, text="✅ Select Current", command=self.select_current).pack(side="left", padx=5)
        
        ttk.Label(action_frame, text="Copy:").pack(side="left", padx=(20, 5))
        self.copy_var = tk.StringVar(value=CopyOption.COPY_TEXT.value)
        copy_combo = ttk.Combobox(
            action_frame,
            textvariable=self.copy_var,
            values=[c.value for c in CopyOption],
            state="readonly",
            width=20
        )
        copy_combo.pack(side="left", padx=5)
        ttk.Button(action_frame, text="📋 Copy", command=self.copy_selected).pack(side="left", padx=5)

        ttk.Label(action_frame, text="Download:").pack(side="left", padx=(20, 5))
        self.download_var = tk.StringVar(value=DownloadOption.DOWNLOAD_TXT.value)
        download_combo = ttk.Combobox(
            action_frame,
            textvariable=self.download_var,
            values=[d.value for d in DownloadOption],
            state="readonly",
            width=20
        )
        download_combo.pack(side="left", padx=5)
        ttk.Button(action_frame, text="📄 Download", command=self.download_selected).pack(side="left", padx=5)

    def start_generation(self) -> None:
        content = self.input_text.get("1.0", "end")
        output_format = self.format_var.get()
        tone_str = self.tone_var.get()
        audience_str = self.audience_var.get()
        api_key = self.api_key_var.get()

        self.generate_button.config(state="disabled")
        for tab in self.output_tabs:
            tab.delete("1.0", "end")
            tab.insert("end", "Generating...")

        thread = threading.Thread(
            target=self._generate_worker,
            args=(content, output_format, tone_str, audience_str, api_key),
            daemon=True,
        )
        thread.start()

    def _generate_worker(self, content: str, output_format: str, tone_str: str, audience_str: str, api_key: str) -> None:
        try:
            tone = Tone[tone_str.upper().replace(" ", "_")]
            audience = Audience[audience_str.upper().replace(" ", "_")]
            
            results = generate_with_gemini(content, output_format, tone, audience, api_key, num_variations=3)
            self.root.after(0, lambda outputs=results: self._show_outputs(outputs))
        except Exception as exc:
            error_message = str(exc)
            self.root.after(0, lambda message=error_message: self._show_error(message))
        finally:
            self.root.after(0, lambda: self.generate_button.config(state="normal"))

    def _show_outputs(self, outputs: List[str]) -> None:
        self.generated_outputs = outputs
        self.current_selection = 0
        
        for i, output_text in enumerate(self.output_tabs):
            output_text.delete("1.0", "end")
            output_text.insert("end", outputs[i] if i < len(outputs) else "")
        
        self.notebook.select(0)

    def _show_error(self, message: str) -> None:
        for tab in self.output_tabs:
            tab.delete("1.0", "end")
            tab.insert("end", f"Error: {message}")
        messagebox.showerror("Generation failed", message)

    def select_current(self) -> None:
        current_tab = self.notebook.index("current")
        self.current_selection = current_tab
        messagebox.showinfo("Success", f"Variation {current_tab + 1} selected!")

    def copy_selected(self) -> None:
        if not self.generated_outputs:
            messagebox.showwarning("Warning", "No content generated yet")
            return
        
        selected_text = self.generated_outputs[self.current_selection]
        copy_option_str = self.copy_var.get()
        copy_option = CopyOption[copy_option_str.upper().replace(" ", "_")]
        
        msg = copy_to_clipboard(selected_text, copy_option)
        messagebox.showinfo("Copy", msg)

    def download_selected(self) -> None:
        if not self.generated_outputs:
            messagebox.showwarning("Warning", "No content generated yet")
            return
        
        selected_text = self.generated_outputs[self.current_selection]
        download_option_str = self.download_var.get()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if "TXT" in download_option_str:
            filename = f"content_{timestamp}.txt"
        elif "PDF" in download_option_str:
            filename = f"content_{timestamp}.pdf"
        elif "DOCX" in download_option_str:
            filename = f"content_{timestamp}.docx"
        
        try:
            download_option = DownloadOption[download_option_str.upper().replace(" ", "_")]
            save_to_file(selected_text, filename, download_option)
            messagebox.showinfo("Success", f"File saved as {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to download: {str(e)}")


def run_tkinter() -> None:
    root = tk.Tk()
    ttk.Style().theme_use("clam")
    TkinterApp(root)
    root.mainloop()


if is_streamlit_runtime():
    run_streamlit()
elif __name__ == "__main__":
    run_tkinter()