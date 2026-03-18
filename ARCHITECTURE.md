# 🏗️ System Architecture & Structure

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                      │
├──────────────────────┬──────────────────────────────────────┤
│   Tkinter Desktop    │      Streamlit Web                   │
│  (app.py)            │      (app.py)                        │
│                      │                                      │
│  - Main Window       │  - Sidebar Settings                  │
│  - Input Fields      │  - Column Layout                     │
│  - Tab Control       │  - Tab Interface                     │
│  - Action Buttons    │  - Web Components                    │
└──────────┬───────────┴──────────────────────┬───────────────┘
           │                                   │
           └───────────────┬───────────────────┘
                           │
        ┌──────────────────▼──────────────────┐
        │   CONFIGURATION & SELECTION LAYER   │
        ├─────────────────────────────────────┤
        │  • Tone Variable                    │
        │  • Audience Variable                │
        │  • Format Selection                 │
        │  • API Key Input                    │
        │  • Copy/Download Options            │
        └──────────────────┬──────────────────┘
                           │
        ┌──────────────────▼──────────────────┐
        │     ENUM DEFINITION LAYER           │
        ├─────────────────────────────────────┤
        │  ┌─────────────────────────────────┐│
        │  │ Tone(Enum)                      ││
        │  │ - PROFESSIONAL                  ││
        │  │ - CASUAL                        ││
        │  │ - HUMOROUS                      ││
        │  │ - GEN_Z                         ││
        │  │ - MOTIVATIONAL                  ││
        │  │ - PERSUASIVE                    ││
        │  └─────────────────────────────────┘│
        │  ┌─────────────────────────────────┐│
        │  │ Audience(Enum)                  ││
        │  │ - STUDENTS                      ││
        │  │ - PROFESSIONALS                 ││
        │  │ - BEGINNERS                     ││
        │  │ - CONTENT_CREATORS              ││
        │  │ - ENTREPRENEURS                 ││
        │  └─────────────────────────────────┘│
        │  ┌─────────────────────────────────┐│
        │  │ CopyOption(Enum)                ││
        │  │ - COPY_TEXT                     ││
        │  │ - COPY_WITH_FORMATTING          ││
        │  │ - COPY_AS_MARKDOWN              ││
        │  └─────────────────────────────────┘│
        │  ┌─────────────────────────────────┐│
        │  │ DownloadOption(Enum)            ││
        │  │ - DOWNLOAD_TXT                  ││
        │  │ - DOWNLOAD_PDF                  ││
        │  │ - DOWNLOAD_DOCX                 ││
        │  └─────────────────────────────────┘│
        └──────────────────┬──────────────────┘
                           │
        ┌──────────────────▼──────────────────┐
        │   PROMPT ENGINEERING LAYER          │
        ├─────────────────────────────────────┤
        │  build_prompt()                     │
        │  • Content                          │
        │  • Output Format                    │
        │  • Tone                             │
        │  • Audience                         │
        │  • Instructions                     │
        │                                     │
        │  Returns: Optimized prompt string   │
        └──────────────────┬──────────────────┘
                           │
        ┌──────────────────▼──────────────────┐
        │    GENERATION LAYER (Gemini API)    │
        ├─────────────────────────────────────┤
        │  generate_with_gemini()             │
        │  • Calls Gemini 2.5 Flash           │
        │  • 3 variations per request         │
        │  • Error handling                   │
        │  • Response parsing                 │
        │                                     │
        │  Returns: List[str] (3 outputs)     │
        └──────────────────┬──────────────────┘
                           │
        ┌──────────────────▼──────────────────┐
        │    EXPORT/ACTION LAYER              │
        ├─────────────────────────────────────┤
        │  ┌─────────────────────────────────┐│
        │  │ copy_to_clipboard()             ││
        │  │ - Uses pyperclip                ││
        │  │ - 3 format options              ││
        │  └─────────────────────────────────┘│
        │  ┌─────────────────────────────────┐│
        │  │ save_to_file()                  ││
        │  │ - TXT: Direct write             ││
        │  │ - PDF: reportlab                ││
        │  │ - DOCX: python-docx             ││
        │  └─────────────────────────────────┘│
        │  ┌─────────────────────────────────┐│
        │  │ generate_pdf()                  ││
        │  │ - reportlab integration         ││
        │  └─────────────────────────────────┘│
        │  ┌─────────────────────────────────┐│
        │  │ generate_docx()                 ││
        │  │ - python-docx integration       ││
        │  └─────────────────────────────────┘│
        └──────────────────┬──────────────────┘
                           │
           ┌───────────────▼───────────────┐
           │   OUTPUT DELIVERY             │
           ├───────────────────────────────┤
           │ • Clipboard (user paste)      │
           │ • TXT File                    │
           │ • PDF File                    │
           │ • DOCX File                   │
           └───────────────────────────────┘
```

---

## Component Interaction Flow

### Desktop (Tkinter) Flow

```
User Input
    ↓
[API Key, Format, Tone, Audience, Content]
    ↓
Generate Button Clicked
    ↓
Input Validation
    ├─ Empty content check
    └─ API key check
    ↓
Threading (non-blocking)
    ↓
build_prompt() → Generate Prompt
    ↓
generate_with_gemini() → 3 API Calls
    ├─ Variation 1
    ├─ Variation 2
    └─ Variation 3
    ↓
Update UI (Tab 1, 2, 3)
    ↓
User selects Tab (selects variation)
    ↓
Copy or Download Action
    ├─ Copy: copy_to_clipboard()
    └─ Download: save_to_file()
    ↓
Success Message
```

---

## Tkinter UI Structure

```
┌────────────────────────────────────────────┐
│  Content Repurposer Pro      [X]           │
├────────────────────────────────────────────┤
│  Gemini API Key                            │
│  [*****|***]                               │
│                                            │
│  ┌─────────────┬──────────────┬──────────┐│
│  │Target Format│     Tone     │Audience  ││
│  │[Dropdown V] │[Dropdown  V] │[Combo V] ││
│  └─────────────┴──────────────┴──────────┘│
│                                            │
│  Source content                            │
│  ┌────────────────────────────────────────┐│
│  │                                        ││
│  │   [User pastes content here]           ││
│  │                                        ││
│  └────────────────────────────────────────┘│
│  [🚀 Generate 3 Variations]                │
│                                            │
│  Generated Variations                      │
│  ┌─[Var 1]──[Var 2]──[Var 3]─────────────┐│
│  │ │                                    │ │
│  │ │  Generated content shows here      │ │
│  │ │                                    │ │
│  │ │                                    │ │
│  │ └────────────────────────────────────┘ │
│  │                                        │
│  │  [✅ Select] [Copy ▼] [📋] [Download ▼]│
│  │                                        │
│  └────────────────────────────────────────┘
└────────────────────────────────────────────┘
```

---

## Streamlit UI Structure

### Sidebar

```
Settings
─────────────────────
Gemini API Key
[*****]

Content Options
─────────────────────
Target format
[Dropdown ▼]

Tone
[Dropdown ▼]

Audience
[Dropdown ▼]
```

### Main Area

```
┌─────────────────────────┬──────────────────┐
│                         │                  │
│  Input                  │  Generated       │
│  ─────────────────────  │  ──────────────  │
│                         │                  │
│  [Paste content here]   │  [🚀 Generate]   │
│                         │                  │
│  (300 height)           │                  │
│                         │                  │
│                         │                  │
│                         │  [Variation 1]   │
│                         │  ✅ Select       │
│                         │  📋 Copy ▼       │
│                         │  📄 Download ▼   │
│                         │                  │
│                         │  [Variation 2]   │
│                         │  ✅ Select       │
│                         │  📋 Copy ▼       │
│                         │  📄 Download ▼   │
│                         │                  │
│                         │  [Variation 3]   │
│                         │  ✅ Select       │
│                         │  📋 Copy ▼       │
│                         │  📄 Download ▼   │
│                         │                  │
└─────────────────────────┴──────────────────┘
```

---

## Data Flow Diagram

```
┌─────────────────┐
│  User Input     │
├─────────────────┤
│ • Content       │
│ • Format        │
│ • Tone (Enum)   │
│ • Audience(Enum)│
│ • API Key       │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────┐
│   Prompt Builder                │
│   build_prompt()                │
├─────────────────────────────────┤
│ INPUT:                          │
│ - Content (str)                 │
│ - Format (str)                  │
│ - Tone (Enum.value)             │
│ - Audience (Enum.value)         │
│                                 │
│ OUTPUT:                         │
│ - Optimized prompt (str)        │
└────────┬────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│  Generation Engine                    │
│  generate_with_gemini()               │
├──────────────────────────────────────┤
│ for i in range(3):                    │
│   ├─ Build variation-specific prompt  │
│   ├─ Call Gemini API                  │
│   ├─ Parse response                   │
│   └─ Append to results list           │
│                                       │
│ OUTPUT: List[str] (3 strings)         │
└────────┬─────────────────────────────┘
         │
         ├─────────────┬────────────────┬──────────────┐
         │             │                │              │
         ▼             ▼                ▼              ▼
    ┌────────┐  ┌────────┐        ┌────────┐     ┌────────┐
    │  Tab 1 │  │  Tab 2 │        │ Tab 3  │     │Display │
    │Var 1   │  │Var 2   │        │Var 3   │     │Results │
    └───┬────┘  └───┬────┘        └───┬────┘     └────┬───┘
        │          │                   │              │
        └──────────┴───────────────────┴──────────────┘
                         │
                         ▼ (User clicks Copy/Download)
                ┌────────────────────┐
                │ Select Action       │
                ├────────────────────┤
                │ ┌─────────────────┐ │
                │ │ Copy Options ▼  │ │
                │ └─────────────────┘ │
                │ ┌─────────────────┐ │
                │ │ Download Opt ▼  │ │
                │ └─────────────────┘ │
                └────────┬────────────┘
                         │
         ┌───────────────┼───────────────┐
         │               │               │
         ▼               ▼               ▼
    ┌────────┐      ┌────────┐     ┌─────────┐
    │Clipboard│      │ TXT    │     │PDF/DOCX │
    │(Text)  │      │ File   │     │ Files   │
    └────────┘      └────────┘     └─────────┘
```

---

## Class Relationships

```
┌──────────────────────────────────────────────────────────┐
│                        App Setup                          │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌───────────────────────────────────────────────────┐   │
│  │              Enums (Classification)                │   │
│  ├───────────────────────────────────────────────────┤   │
│  │  • Tone (6 options)                               │   │
│  │  • Audience (5 options)                           │   │
│  │  • CopyOption (3 options)                         │   │
│  │  • DownloadOption (3 options)                     │   │
│  └───────────────┬───────────────────────────────────┘   │
│                  │                                        │
│                  ▼                                        │
│  ┌───────────────────────────────────────────────────┐   │
│  │          Core Functions                           │   │
│  ├───────────────────────────────────────────────────┤   │
│  │  • build_prompt()                                 │   │
│  │  • generate_with_gemini()                         │   │
│  │  • copy_to_clipboard()                            │   │
│  │  • generate_pdf()                                 │   │
│  │  • generate_docx()                                │   │
│  │  • save_to_file()                                 │   │
│  └───────────────┬───────────────────────────────────┘   │
│                  │                                        │
│                  ▼                                        │
│  ┌───────────────────────────────────────────────────┐   │
│  │         UI Framework                              │   │
│  ├───────────────────────────────────────────────────┤   │
│  │  • TkinterApp (Desktop)                           │   │
│  │    - __init__()                                   │   │
│  │    - start_generation()                           │   │
│  │    - _generate_worker()                           │   │
│  │    - _show_outputs()                              │   │
│  │    - select_current()                             │   │
│  │    - copy_selected()                              │   │
│  │    - download_selected()                          │   │
│  │                                                   │   │
│  │  • run_streamlit() (Web)                          │   │
│  │    - Sidebar configuration                        │   │
│  │    - Main content layout                          │   │
│  │    - Tab management                               │   │
│  │    - Event handling                               │   │
│  └───────────────┬───────────────────────────────────┘   │
│                  │                                        │
│                  ▼                                        │
│  ┌───────────────────────────────────────────────────┐   │
│  │      Runtime Detection                            │   │
│  ├───────────────────────────────────────────────────┤   │
│  │  • is_streamlit_runtime()                         │   │
│  │  • run_tkinter()                                  │   │
│  │  • Main execution block                           │   │
│  └───────────────────────────────────────────────────┘   │
│                                                           │
└──────────────────────────────────────────────────────────┘
```

---

## External Dependencies

```
┌──────────────────────────────────────────────────────────┐
│                  External Libraries                       │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌─────────────────────────────────────────────────┐     │
│  │ google.genai                                    │     │
│  │ └─ Gemini API Client                            │     │
│  │    └─ generate_content()                        │     │
│  └─────────────────────────────────────────────────┘     │
│                                                           │
│  ┌─────────────────────────────────────────────────┐     │
│  │ docx (python-docx)                              │     │
│  │ └─ Document class                               │     │
│  │    └─ add_paragraph(), save()                   │     │
│  └─────────────────────────────────────────────────┘     │
│                                                           │
│  ┌─────────────────────────────────────────────────┐     │
│  │ reportlab                                       │     │
│  │ ├─ SimpleDocTemplate (PDF builder)              │     │
│  │ ├─ Paragraph (PDF text)                         │     │
│  │ ├─ getSampleStyleSheet()                        │     │
│  │ └─ Spacer                                       │     │
│  └─────────────────────────────────────────────────┘     │
│                                                           │
│  ┌─────────────────────────────────────────────────┐     │
│  │ pyperclip                                       │     │
│  │ └─ copy() / Clipboard operations                │     │
│  └─────────────────────────────────────────────────┘     │
│                                                           │
│  ┌─────────────────────────────────────────────────┐     │
│  │ streamlit (optional)                            │     │
│  │ ├─ st.text_input()                              │     │
│  │ ├─ st.selectbox()                               │     │
│  │ ├─ st.text_area()                               │     │
│  │ ├─ st.tabs()                                    │     │
│  │ └─ st.download_button()                         │     │
│  └─────────────────────────────────────────────────┘     │
│                                                           │
│  ┌─────────────────────────────────────────────────┐     │
│  │ tkinter (built-in)                              │     │
│  │ ├─ tk.Tk (main window)                          │     │
│  │ ├─ ttk.Frame / Label / Button                   │     │
│  │ ├─ scrolledtext.ScrolledText                    │     │
│  │ ├─ ttk.Notebook (tabs)                          │     │
│  │ └─ ttk.Combobox                                 │     │
│  └─────────────────────────────────────────────────┘     │
│                                                           │
└──────────────────────────────────────────────────────────┘
```

---

## Enum Values Reference

```
Tone:
├─ PROFESSIONAL     → "Professional"
├─ CASUAL           → "Casual"
├─ HUMOROUS         → "Humorous"
├─ GEN_Z            → "Gen Z"
├─ MOTIVATIONAL     → "Motivational"
└─ PERSUASIVE       → "Persuasive"

Audience:
├─ STUDENTS         → "Students"
├─ PROFESSIONALS    → "Professionals"
├─ BEGINNERS        → "Beginners"
├─ CONTENT_CREATORS → "Content Creators"
└─ ENTREPRENEURS    → "Entrepreneurs"

CopyOption:
├─ COPY_TEXT             → "Copy Text"
├─ COPY_WITH_FORMATTING  → "Copy with Formatting"
└─ COPY_AS_MARKDOWN      → "Copy as Markdown"

DownloadOption:
├─ DOWNLOAD_TXT  → "Download as TXT"
├─ DOWNLOAD_PDF  → "Download as PDF"
└─ DOWNLOAD_DOCX → "Download as DOCX"
```

---

This architecture ensures:

- ✅ Modularity (separate concerns)
- ✅ Scalability (easy to add options)
- ✅ Maintainability (clear structure)
- ✅ Flexibility (both UI options)
- ✅ Extensibility (easy enhancements)
