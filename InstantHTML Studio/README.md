# HTML Quick-Styler

An AI-powered HTML generation assistant that creates professional, responsive web pages using IBM Granite 3.3 2B Instruct and Gradio.

## 🌟 Features

- **AI-Powered Generation**: Uses IBM Granite 3.3 2B Instruct to analyze requirements and generate code
- **Semantic HTML5**: Generates proper semantic HTML structure with accessibility in mind
- **Modern CSS Styling**: Creates responsive, mobile-first CSS with modern design patterns
- **Multiple Page Types**: Support for landing pages, portfolios, blogs, dashboards, and more
- **Responsive Design**: Automatic mobile optimization with Flexbox and CSS Grid
- **Live Preview**: Real-time preview of generated pages
- **Easy Export**: Export generated code as complete HTML files
- **Interactive UI**: Built with Gradio for intuitive user experience

## 📋 Requirements

- Python 3.8+
- Gradio
- Requests
- python-dotenv
- LangChain (optional, for advanced features)

## 🚀 Installation

1. **Clone or download the project**
   ```bash
   cd "d:\InstantHTML Studio"
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API credentials** (if using IBM Granite API)
   ```bash
   # Copy the example environment file
   copy .env.example .env
   
   # Edit .env with your IBM Granite API credentials
   # GRANITE_API_URL=https://your-api-endpoint
   # GRANITE_API_KEY=your_api_key
   ```

## 💻 Usage

### Running the Application

```bash
python src/app.py
```

The Gradio interface will launch at `http://localhost:7860`

### Command Line Usage

You can also use the HTML generator programmatically:

```python
from src.html_generator import HTMLGenerator

# Initialize generator
generator = HTMLGenerator()

# Generate a page
result = generator.generate(
    user_requirement="Create a modern landing page with hero section and features",
    page_type="landing"
)

print(result.html)  # Generated HTML
print(result.css)   # Generated CSS
print(result.metadata)  # Page metadata
```

## 📝 Page Types

The generator supports multiple page templates:

- **general**: Basic page structure
- **landing**: Hero section with features and CTA
- **portfolio**: Showcase projects with grid layout
- **blog**: Article-focused with clean typography
- **dashboard**: Admin/analytics dashboard layout

## 🎨 Customization

### Adding New Templates

Edit `src/html_generator.py` and add a new template method:

```python
def _custom_template(self, requirement: str) -> GeneratedPage:
    """Generate custom template"""
    html = """<!-- Your HTML -->"""
    css = """/* Your CSS */"""
    return GeneratedPage(html=html, css=css)
```

### Modifying Styling

All CSS uses CSS variables for easy theming:

```css
:root {
    --primary: #3b82f6;
    --secondary: #1f2937;
    --accent: #f59e0b;
}
```

## 🔧 Configuration

### Environment Variables

Create `.env` file:

```env
# API Configuration
GRANITE_API_URL=https://api.example.com/v1
GRANITE_API_KEY=your_api_key_here

# App Settings
DEBUG=True
PORT=7860
SHARE=False  # Share link for Gradio
```

## 📦 Output

Generated files are saved to the `output/` directory with:

- Complete HTML structure
- Embedded CSS styling
- Optional JavaScript functionality
- Responsive design for all screen sizes

## 🏗️ Project Structure

```
d:\InstantHTML Studio/
├── src/
│   ├── app.py              # Main Gradio application
│   └── html_generator.py   # HTML/CSS generation logic
├── templates/              # Custom templates storage
├── examples/               # Example usage and prompts
├── output/                 # Generated files
├── requirements.txt        # Python dependencies
├── .env.example           # Environment template
└── README.md              # This file
```

## 🔌 IBM Granite Integration

The generator connects to IBM Granite 3.3 2B Instruct for:

- Understanding complex user requirements
- Generating semantic HTML structure
- Creating modern CSS styling
- Producing accessible layouts
- Optimizing for performance

If the API is unavailable, the system falls back to pre-built templates.

## 🌐 Browser Compatibility

Generated pages support:

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## 📱 Responsive Breakpoints

CSS includes media queries for:

- **sm**: 480px (mobile)
- **md**: 768px (tablet)
- **lg**: 1200px (desktop)

## 🚀 Performance Optimization

Generated pages include:

- CSS variables for theming
- Smooth transitions and animations
- Optimized font loading
- Minimal JavaScript bloat
- Clean, semantic HTML

## 🤝 Contributing

To improve the project:

1. Add new page templates in `html_generator.py`
2. Enhance CSS styling and animations
3. Improve prompt engineering for better AI responses
4. Add new page type options

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Troubleshooting

### Gradio not launching
- Ensure port 7860 is available
- Check if dependencies are installed: `pip install -r requirements.txt`

### API connection issues
- Verify GRANITE_API_URL and GRANITE_API_KEY in .env
- Check internet connection
- The system will use fallback templates if API is unavailable

### Generated HTML not displaying correctly
- Ensure CSS is properly embedded in HTML
- Check browser console for JavaScript errors
- Test in different browsers

## 📞 Support

For issues or questions:

1. Check the Examples folder for usage patterns
2. Review the generated HTML/CSS for syntax errors
3. Verify API credentials if using real Granite API

---

**Built with❤️ using Gradio and IBM Granite AI**
