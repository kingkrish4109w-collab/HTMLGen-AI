# HTML Quick-Styler - Getting Started Guide

## 🚀 Quick Start

### Option 1: Windows Users (Easiest)
```bash
run.bat
```
The script will:
- Create a virtual environment
- Install dependencies
- Launch the Gradio interface
- Open at http://localhost:7860

### Option 2: Linux/Mac Users
```bash
chmod +x run.sh
./run.sh
```

### Option 3: Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python src/app.py
```

## 📝 First Steps

1. **Choose a Page Type**
   - General: Basic page structure
   - Landing: Marketing pages with hero section
   - Portfolio: Showcase your work
   - Blog: Article-focused pages
   - Dashboard: Admin/analytics interfaces

2. **Describe Your Requirements**
   - Be specific about what you want
   - Include details about layout, colors, content
   - Mention any specific features needed

3. **Generate**
   - Click "Generate Page" button
   - Wait for AI to create your page
   - Preview appears automatically

4. **Customize (Optional)**
   - Click on HTML/CSS tabs to view code
   - Make any manual edits if needed
   - Regenerate with new requirements

5. **Export**
   - Enter a filename
   - Click "Export to File"
   - File saved to output/ folder

## ⚙️ Configuration

Edit `.env` file to configure:

```env
# If using real Granite API
GRANITE_API_URL=https://your-api-endpoint
GRANITE_API_KEY=your-api-key

# App settings
DEBUG=True          # Show debug info
PORT=7860           # Server port
SHARE=False         # Create shareable link
```

Without API credentials, the app uses fallback templates.

## 🎯 Example Prompts

### Landing Page
```
Create a modern landing page for a SaaS startup offering AI analytics.
Include hero section with headline, features grid, testimonials, and pricing table.
Use blue primary color, clean design, professional typography.
```

### Portfolio
```
Build a photography portfolio website with:
- Grid gallery of 12 photos
- About section with bio
- Contact information
- Elegant dark theme with white accents
```

### Blog
```
Create a tech blog homepage with:
- Featured article highlight
- 8 recent articles in a grid
- Category tags
- Search box
- Clean minimal design
```

## 📂 Project Structure

```
InstantHTML Studio/
├── src/
│   ├── app.py           # Main Gradio app
│   ├── html_generator.py # HTML/CSS generation
│   ├── config.py        # Settings
│   └── utils.py         # Helper functions
├── output/              # Generated files (auto-created)
├── examples/            # Usage examples
├── requirements.txt     # Dependencies
├── .env.example        # Config template
├── run.bat             # Windows launcher
├── run.sh              # Linux/Mac launcher
└── README.md           # Full documentation
```

## 🔧 Troubleshooting

### "Port already in use"
Change PORT in .env or stop the app using port 7860

### "Module not found"
Run: `pip install -r requirements.txt`

### "API connection failed"
The app will use fallback templates automatically

### "File export failed"
Ensure `output/` directory exists and has write permissions

## 💡 Tips

- **Save your favorites**: Copy generated HTML files to keep them
- **Customize CSS**: Edit the CSS code in the interface
- **Batch generate**: Generate multiple pages and compare
- **Mobile test**: Use browser DevTools to test responsiveness

## 📚 Learn More

- See [README.md](../README.md) for full documentation
- Check [examples/usage_examples.md](../examples/usage_examples.md) for code samples
- Review [src/config.py](../src/config.py) for configuration options

## 🎨 Customization Tips

### Change Color Scheme
Edit CSS in the output to modify these variables:
```css
:root {
    --primary: #3b82f6;     /* Your primary color */
    --secondary: #1f2937;   /* Dark backgrounds */
    --accent: #f59e0b;      /* Highlight/CTA color */
}
```

### Add More Content
Generated HTML uses semantic structure - edit as template and add your content.

### Improve Responsive Design
Test at different screen sizes (mobile: 480px, tablet: 768px, desktop: 1200px)

## 🚀 Next Steps

1. Generate your first page
2. Export and open in browser
3. Customize HTML/CSS as needed
4. Deploy to web server

---

**Questions?** Check README.md or examples/ folder for more info.

Happy designing! 🎉
