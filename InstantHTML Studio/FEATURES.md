# HTML Quick-Styler - Project Overview

## 📋 What You Have

You now have a complete **AI-powered HTML generation system** that includes:

### Core Components

**1. Gradio Web Interface** (`src/app.py`)
- User-friendly web application for generating pages
- Live preview of generated HTML
- Export functionality for saving files
- Support for multiple page types

**2. HTML/CSS Generator** (`src/html_generator.py`)
- AI-powered generation using IBM Granite 3.3 2B Instruct
- 5 built-in templates (landing, portfolio, blog, dashboard, general)
- Fallback templates when API is unavailable
- Semantic HTML5 with responsive CSS

**3. Configuration System** (`src/config.py`)
- Centralized settings management
- CSS variable theming
- Responsive breakpoint definitions
- API integration settings

**4. Utility Functions** (`src/utils.py`)
- File operations and validation
- HTML/CSS validation
- Page metadata extraction
- Filename sanitization

### Project Structure

```
InstantHTML Studio/
├── src/                    # Application source code
│   ├── app.py             # Main Gradio application
│   ├── html_generator.py  # HTML/CSS generation logic
│   ├── config.py          # Configuration settings
│   └── utils.py           # Utility functions
├── output/                # Generated HTML files (created on export)
├── examples/              # Usage examples and documentation
├── requirements.txt       # Python dependencies
├── .env.example          # Environment configuration template
├── run.bat               # Windows startup script
├── run.sh                # Linux/Mac startup script
├── test_setup.py         # System verification script
├── GETTING_STARTED.md    # Quick start guide
├── README.md             # Full documentation
└── .gitignore            # Git ignore settings
```

## 🎯 Key Features

✅ **AI-Powered Generation**
- Uses IBM Granite 3.3 2B Instruct for intelligent page creation
- Understands complex user requirements
- Generates production-ready code

✅ **Multiple Page Types**
- Landing pages (marketing focused)
- Portfolio pages (showcase work)
- Blog platforms (content focused)
- Dashboards (analytics/admin)
- General pages (flexible template)

✅ **Professional Quality**
- Semantic HTML5 structure
- Modern CSS with Flexbox/Grid
- Mobile-first responsive design
- Accessibility features (ARIA, semantic tags)
- Smooth animations and transitions

✅ **Easy to Use**
- Intuitive Gradio interface
- Real-time preview
- One-click export
- No coding required

✅ **Customizable**
- CSS variables for theming
- Editable source code
- Easy template modifications
- Extensible architecture

## 🚀 Getting Started

### Quick Start (Windows)
```bash
run.bat
```

### Quick Start (Linux/Mac)
```bash
chmod +x run.sh
./run.sh
```

### Or Manual Start
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python src/app.py
```

The app will open at: **http://localhost:7860**

## 📝 Example Workflow

1. **Select Page Type**: Choose what kind of page you want (landing, blog, etc.)

2. **Enter Requirements**: Describe what you want
   ```
   Create a modern landing page for an AI startup
   with hero section, feature cards, and CTA button
   ```

3. **Generate**: Click the "Generate Page" button

4. **Preview**: See the result instantly in the browser

5. **Export**: Save as complete HTML file with embedded CSS

6. **Deploy**: Use the HTML file on your website

## 🔌 API Integration

The system supports IBM Granite 3.3 2B Instruct through API:

```env
GRANITE_API_URL=https://your-api-endpoint
GRANITE_API_KEY=your-api-key
```

**Without API credentials**, the system automatically uses professional fallback templates that are fully functional and production-ready.

## ⚙️ Configuration

Edit `.env` file to customize:

```env
GRANITE_API_URL=      # Your Granite API endpoint
GRANITE_API_KEY=      # Your API key
DEBUG=True            # Enable debug logging
PORT=7860             # Server port
SHARE=False           # Create shareable Gradio link
```

## 📊 Dependencies

```
gradio==4.26.0        # Web UI framework
requests==2.31.0      # HTTP client
python-dotenv==1.0.0  # Environment variables
pydantic==2.5.0       # Data validation
langchain==0.1.10     # Optional: AI chain support
```

All automatically installed by `run.bat/run.sh` or `pip install -r requirements.txt`

## 🧪 Verification

Test your installation:
```bash
python test_setup.py
```

This will verify:
- All modules import correctly
- HTML generation works
- File operations function properly
- Configuration loads correctly

## 📚 Documentation

- **[GETTING_STARTED.md](./GETTING_STARTED.md)** - Quick start guide
- **[README.md](./README.md)** - Complete documentation
- **[examples/usage_examples.md](./examples/usage_examples.md)** - Code examples
- **[src/config.py](./src/config.py)** - Configuration options

## 💡 Use Cases

✅ Marketing landing pages  
✅ Portfolio websites  
✅ Blog platforms  
✅ SaaS pages  
✅ Product pages  
✅ Admin dashboards  
✅ Documentation sites  
✅ Event pages  
✅ Service pages  

## 🔒 Security

- No external data collection
- Runs locally
- API calls (if configured) use secure credentials
- HTML/CSS are static and safe
- No database required

## 🎨 Design Features

Every generated page includes:
- **Responsive Design**: Works on mobile, tablet, desktop
- **Accessibility**: ARIA labels, semantic HTML
- **Performance**: Optimized CSS, minimal JavaScript
- **Theming**: CSS variables for easy customization
- **Modern Design**: Contemporary aesthetics
- **Smooth UX**: Animations and transitions

## 🚀 Deployment

Generated HTML files are complete and ready to deploy:

1. **Static Hosting**: Upload to any web server
2. **CDN**: Copy to any CDN
3. **GitHub Pages**: Perfect for portfolios
4. **Self-Hosted**: Run locally or on your server

No backend or database required - just pure HTML/CSS.

## 💬 Example Use

```python
from src.html_generator import HTMLGenerator

# Create generator
gen = HTMLGenerator()

# Generate a landing page
result = gen.generate(
    "Modern SaaS landing page with pricing",
    page_type="landing"
)

# Get the HTML and CSS
html = result.html
css = result.css

# Save to file
with open("index.html", "w") as f:
    f.write(html)
```

---

## Next Steps

1. **[Start the application](./GETTING_STARTED.md)**
2. **Generate your first page**
3. **Customize as needed**
4. **Export and deploy**

Enjoy creating beautiful web pages! 🎉

---

**HTML Quick-Styler** - Making web design accessible to everyone through AI.
