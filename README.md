# 📝 Content Repurposer Pro

An intelligent content transformation system powered by Google's Gemini 2.5 Flash AI model. Transform any content into multiple tailored variations with customizable tone, audience, and export options.

## ✨ Features

### 🎯 Core Features

- **3-Variation Generation**: Get 3 unique versions of repurposed content in a single request
- **Tone Selection**: Choose from 6 professional tones
  - Professional
  - Casual
  - Humorous
  - Gen Z
  - Motivational
  - Persuasive

- **Audience Targeting**: Tailor content for specific audiences
  - Students
  - Professionals
  - Beginners
  - Content Creators
  - Entrepreneurs

### 📊 Output Formats Supported

Transform your content into:

- Twitter threads
- LinkedIn posts
- Quiz (MCQs)
- Instagram carousel scripts
- Short video scripts
- Blog summaries
- Email newsletters

### 📋 Copy Options

- **Copy Text**: Plain text to clipboard
- **Copy with Formatting**: Preserves formatting in clipboard
- **Copy as Markdown**: Copies with markdown code block

### 📄 Download Options

- **Download as TXT**: Plain text file
- **Download as PDF**: Professional PDF document
- **Download as DOCX**: Microsoft Word document

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Google Gemini API Key (get one at [Google AI Studio](https://aistudio.google.com/app/apikey))

### Installation

1. **Clone or download the project**

   ```bash
   cd d:\COE24
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set API Key** (choose one method)

   **Option A: Environment Variable** (recommended)

   ```bash
   set GEMINI_API_KEY=your_api_key_here
   ```

   **Option B: Enter in UI**
   Just paste your API key when the app starts

### Running the App

#### **Desktop Version (Tkinter)**

```bash
python app.py
```

#### **Web Version (Streamlit)**

```bash
streamlit run app.py
```

## 📖 Usage Guide

### Desktop Interface (Tkinter)

1. **Enter API Key**: Paste your Gemini API key (or use environment variable)
2. **Configure Settings**:
   - Select target format
   - Choose desired tone
   - Select target audience
3. **Paste Content**: Add the source content you want to repurpose
4. **Generate**: Click "🚀 Generate 3 Variations"
5. **Select**: Click "✅ Select Current" to pick your preferred variation
6. **Copy**: Choose copy format and click "📋 Copy"
7. **Download**: Choose download format and click "📄 Download"

### Web Interface (Streamlit)

1. Configure settings in the sidebar
2. Enter source content in the main area
3. Click "🚀 Generate 3 Variations"
4. Review variations in tabs
5. Select your preferred variation
6. Choose copy/download format and execute
7. Files download automatically

## 🛠️ Class Structure

### Enums

```python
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
```

### Key Functions

#### `generate_with_gemini()`

Generates 3 variations of content with specified tone and audience.

```python
def generate_with_gemini(
    content: str,
    output_format: str,
    tone: Tone,
    audience: Audience,
    api_key: str | None = None,
    num_variations: int = 3
) -> List[str]
```

#### `copy_to_clipboard()`

Copies text to clipboard in specified format.

```python
def copy_to_clipboard(text: str, copy_type: CopyOption) -> str
```

#### `save_to_file()`

Saves content to file (TXT, PDF, or DOCX).

```python
def save_to_file(text: str, filename: str, file_type: DownloadOption) -> bool
```

## 🔧 Configuration

### Environment Variables

```bash
GEMINI_API_KEY=your_api_key_here
```

### Model Configuration

The system uses **Gemini 2.5 Flash** by default.
To change it, modify in `app.py`:

```python
MODEL_NAME = "gemini-2.5-flash"  # Change this to use different model
```

## 📦 Dependencies

- **google-genai**: Google Generative AI API
- **python-docx**: DOCX file generation
- **reportlab**: PDF file generation
- **pyperclip**: Clipboard management
- **streamlit**: Web UI (optional)

## 🎨 Architecture

The system follows a modular design:

1. **Enum Classes**: Define all selectable options
2. **Generation Engine**: Core Gemini integration
3. **Export Module**: Copy/Download functionality
4. **UI Layer**: Both desktop (Tkinter) and web (Streamlit)

## 💡 Advanced Features

### Custom Prompt Engineering

The system builds context-aware prompts that include:

- Target format specifications
- Selected tone characteristics
- Audience demographics
- Content preservation requirements

### Variation Generation

Each variation is generated with unique prompts to ensure diversity:

- Variation 1: Primary generation
- Variation 2: With "different take" instruction
- Variation 3: With "fresh angles" instruction

## 🐛 Troubleshooting

### Issue: "Failed to copy to clipboard"

**Solution**: Ensure pyperclip is properly installed:

```bash
pip install --upgrade pyperclip
```

### Issue: PDF generation fails

**Solution**: Some systems require additional system packages. Install reportlab:

```bash
pip install --upgrade reportlab
```

### Issue: API Key not recognized

**Solution**:

- Verify your key is correct at [Google AI Studio](https://aistudio.google.com/app/apikey)
- Remove any leading/trailing spaces
- Restart the application

### Issue: Tkinter not found

**Solution**: Install Tkinter:

```bash
# Windows
python -m pip install tk

# macOS
brew install python-tk@3.10

# Linux
sudo apt-get install python3-tk
```

## 📊 Example Workflow

1. **Input**: Blog article about machine learning
2. **Format**: Instagram carousel script
3. **Tone**: Casual
4. **Audience**: Content Creators
5. **Output**: 3 variations ready for Instagram posting
6. **Action**: Copy as Markdown, download as DOCX

## 🔐 Security Notes

- Never commit your API key to version control
- Store API key in environment variables
- Use `.env` files with tools like `python-dotenv`
- Rotate keys periodically

## 📈 Performance

- **Average Generation Time**: 15-30 seconds for 3 variations
- **Max Content Length**: Depends on API limits (typically 32K tokens)
- **Supported Concurrency**: Single request at a time (queuing recommended)

## 🤝 Contributing

Feel free to extend this system with:

- Additional tone/audience options
- Custom format templates
- Export format support
- Batch processing capabilities

## 📄 License

This project is provided as-is for educational and commercial use.

## 🎓 Learning Resources

- [Google Generative AI API Docs](https://ai.google.dev/)
- [Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Streamlit Documentation](https://docs.streamlit.io/)

## 📞 Support

For issues or questions:

1. Check the troubleshooting section
2. Verify API key and dependencies
3. Review generated logs
4. Consult Gemini API documentation

---

**Happy Content Repurposing! 🚀**
