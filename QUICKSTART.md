# 🚀 Quick Start Guide

## 5-Minute Setup

### Step 1: Get Gemini API Key (2 min)

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key" → "Create API key in new project"
3. Copy your API key

### Step 2: Set Environment Variable (1 min)

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY = "your_api_key_here"
```

**Windows Command Prompt:**

```cmd
set GEMINI_API_KEY=your_api_key_here
```

**macOS/Linux:**

```bash
export GEMINI_API_KEY=your_api_key_here
```

### Step 3: Install Dependencies (1 min)

```bash
cd d:\COE24
pip install -r requirements.txt
```

### Step 4: Run the App (1 min)

**Desktop:**

```bash
python app.py
```

**Web:**

```bash
streamlit run app.py
```

---

## 📚 Common Use Cases

### Use Case 1: Blog to Social Media

**Goal:** Convert a 500-word blog post into Instagram captions

**Steps:**

1. Open the app
2. Select Format: "Instagram carousel script"
3. Select Tone: "Casual" or "Humorous"
4. Select Audience: "Content Creators"
5. Paste your blog excerpt
6. Click "Generate 3 Variations"
7. Choose your favorite variation
8. Click Copy as Markdown
9. Paste into design tool

**Expected Output:** 3 creative Instagram carousel scripts ready to use

---

### Use Case 2: Technical Article for Students

**Goal:** Explain complex concept to students

**Steps:**

1. Select Format: "Blog summary"
2. Select Tone: "Casual"
3. Select Audience: "Students"
4. Paste technical article
5. Generate
6. Download as PDF for sharing

**Expected Output:** Simplified explanation suitable for beginners

---

### Use Case 3: Email Campaign

**Goal:** Create professional email from blog content

**Steps:**

1. Select Format: "Email newsletter"
2. Select Tone: "Professional"
3. Select Audience: "Professionals"
4. Paste article
5. Generate
6. Download as DOCX for editing

**Expected Output:** Professional email ready to customize

---

### Use Case 4: Motivational Content for Entrepreneurs

**Goal:** Create motivational social posts

**Steps:**

1. Select Format: "Twitter thread"
2. Select Tone: "Motivational"
3. Select Audience: "Entrepreneurs"
4. Paste your message
5. Generate 3 variations
6. Copy variations as text for tweeting

**Expected Output:** 3 motivational Twitter threads

---

## 🎨 Tone Selection Guide

| Tone             | Best For                 | Example                  |
| ---------------- | ------------------------ | ------------------------ |
| **Professional** | Business, corporate      | Finance, B2B content     |
| **Casual**       | Social media, blogs      | Instagram, TikTok, blogs |
| **Humorous**     | Entertainment, marketing | Comedy, viral content    |
| **Gen Z**        | Youth marketing          | Trending content, memes  |
| **Motivational** | Inspiration, coaching    | Self-help, leadership    |
| **Persuasive**   | Sales, marketing         | Copywriting, ads         |

---

## 👥 Audience Selection Guide

| Audience             | Characteristics             | Content Style           |
| -------------------- | --------------------------- | ----------------------- |
| **Students**         | Learning-focused, age 18-25 | Educational, simplified |
| **Professionals**    | Career-oriented, age 25-55  | Business, technical     |
| **Beginners**        | No prior knowledge          | Basic, step-by-step     |
| **Content Creators** | Engagement-focused          | Trendy, shareable       |
| **Entrepreneurs**    | Goal-oriented               | Growth, action-focused  |

---

## 💡 Pro Tips

### Tip 1: Batch Different Tones

Generate the same content with different tones to find what resonates:

- Professional version for LinkedIn
- Casual version for Instagram
- Humorous version for Twitter

### Tip 2: Test Audience First

Try the same request with different audiences to see which creates better content:

- Generated for "Students" might be too simplified
- Generated for "Professionals" might be too formal

### Tip 3: Download Multiple Formats

Generate once, download in all 3 formats:

- TXT for quick reference
- PDF for sharing/printing
- DOCX for editing

### Tip 4: Copy as Markdown

Use "Copy as Markdown" when pasting into tools that need code blocks (Discord, Slack, etc.)

### Tip 5: Best Results Checklist

- ✅ Provide clear, complete source content
- ✅ Specify exact target format needed
- ✅ Choose tone matching your brand
- ✅ Select audience you're actually targeting
- ✅ Review all 3 variations before choosing

---

## 🔍 Content Tips by Format

### Twitter Thread

- ✅ Best tone: Casual, Motivational
- ✅ Best audience: Content Creators, Entrepreneurs
- ✅ Tip: Use the casual variation for viral potential

### LinkedIn Post

- ✅ Best tone: Professional, Persuasive
- ✅ Best audience: Professionals, Entrepreneurs
- ✅ Tip: Professional tone works well, Motivational for engagement

### Email Newsletter

- ✅ Best tone: Professional, Persuasive
- ✅ Best audience: Professionals
- ✅ Tip: Download as DOCX for editing before sending

### Instagram Script

- ✅ Best tone: Casual, Humorous, Gen Z
- ✅ Best audience: Content Creators
- ✅ Tip: Humorous tone always performs well

### Quiz (MCQs)

- ✅ Best tone: Professional, Casual
- ✅ Best audience: Students
- ✅ Tip: Professional for serious topics, Casual for fun content

### Blog Summary

- ✅ Best tone: Professional, Casual
- ✅ Best audience: Beginners, Students
- ✅ Tip: Beginners audience produces simplest version

### Short Video Script

- ✅ Best tone: Casual, Gen Z, Humorous
- ✅ Best audience: Content Creators
- ✅ Tip: Gen Z tone works great for viral videos

---

## 🐛 Troubleshooting Quick Fixes

### App starts but shows "Generating..." forever

**Solution:** Check API key is correct

```bash
echo %GEMINI_API_KEY%  # Windows
echo $GEMINI_API_KEY   # macOS/Linux
```

### "Copy Text" doesn't work

**Solution:** Reinstall pyperclip

```bash
pip install --upgrade pyperclip
```

### PDF download fails

**Solution:** Install reportlab

```bash
pip install reportlab
```

### Tkinter not found

**Solution:** Install python-tk

```bash
pip install tk
```

### Want to switch to web version

```bash
# First install streamlit if not already
pip install streamlit

# Then run
streamlit run app.py
```

---

## 📊 Performance Expectations

| Metric                        | Value         |
| ----------------------------- | ------------- |
| Time to generate 3 variations | 15-30 seconds |
| Max content length            | ~32,000 words |
| Copy to clipboard             | <1 second     |
| Download TXT                  | <1 second     |
| Download PDF                  | 2-5 seconds   |
| Download DOCX                 | 2-5 seconds   |

---

## 🎯 Next Steps

1. **Try Desktop Version First**
   - More responsive for quick tests
   - Use Streamlit for team feedback

2. **Run Your First Generation**
   - Pick simple blog paragraph
   - Use Professional tone + Professionals audience
   - Generate and test

3. **Explore Different Combinations**
   - Try all tones on same content
   - Try all audiences on same content
   - Find your best combo

4. **Integrate into Workflow**
   - Bookmark for quick access
   - Save best prompts for reuse
   - Create templates for common tasks

---

## 📞 Need Help?

1. **Check README.md** for detailed feature documentation
2. **Check FEATURES.md** for technical implementation details
3. **Review code comments** in app.py
4. **Test with sample content** before important documents

---

## ✨ You're All Set!

**Your enhanced content repurposer is ready to use. Enjoy! 🎉**

Start with the use cases above and adapt them for your needs!
