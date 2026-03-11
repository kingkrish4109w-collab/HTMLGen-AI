# HTML Quick-Styler Usage Examples

## Example Prompts

### Landing Page for Tech Startup

```
Create a modern landing page for a tech startup. Include:
- Sticky navigation with logo and menu
- Hero section with headline and CTA button
- Features section with 3 feature cards
- Testimonials from clients
- Footer with links and contact info
- Professional color scheme with blues and grays
- Smooth animations and hover effects
- Mobile responsive design
```

### Portfolio Website

```
Build a professional portfolio website for a freelance designer. Features:
- Header with navigation
- About section with bio and skills
- Portfolio grid showcasing 6 projects with images and descriptions
- Contact section with email
- Clean, minimalist design with focus on typography
- Dark theme with accent colors
- Fully responsive for phone and desktop
```

### Blog Platform

```
Create a blog homepage with:
- Bold header with blog title
- List of recent blog posts with dates and snippets
- Search functionality layout
- Categories sidebar
- Professional serif font for readability
- Light background with good contrast
- Featured post highlight
- Pagination for posts
```

### E-commerce Product Page

```
Design a product page for an online store:
- Product image gallery on left
- Product details on right (name, price, rating)
- Multiple color/size options
- Quantity selector and Add to Cart button
- Product description and specifications
- Customer reviews section
- Related products carousel
- Trust badges and shipping info
```

### Dashboard Interface

```
Create an admin dashboard layout:
- Sidebar navigation with menu items
- Top bar with title and user menu
- Grid of metric cards showing KPIs
- Recent activity section
- Charts and graphs layout (CSS only)
- Professional dark theme
- Responsive for mobile devices
- Clear visual hierarchy
```

### Services Page

```
Build a services page for a consulting firm:
- Hero section with tagline
- Grid of 4 service cards
- Each card has icon, title, and description
- Call-to-action button on each card
- Pricing section
- FAQ accordion layout
- Testimonials carousel
- Contact CTA at bottom
- Professional corporate design
```

## Python Usage Examples

### Basic Generation

```python
from src.html_generator import HTMLGenerator

generator = HTMLGenerator()

result = generator.generate(
    user_requirement="Create a beautiful landing page for a coffee shop",
    page_type="landing"
)

print(result.html)
print(result.css)
```

### With Full Configuration

```python
from src.html_generator import HTMLGenerator

# Initialize with custom API endpoint (if using local Granite)
generator = HTMLGenerator(
    api_url="http://localhost:8000/api",
    api_key="your-api-key"
)

result = generator.generate(
    user_requirement="""
    Create a portfolio website for a photographer:
    - Gallery with grid layout
    - About section
    - Contact form
    - Beautiful typography
    - Dark theme
    """,
    page_type="portfolio"
)

# Access generated content
print("HTML Code:")
print(result.html)
print("\nCSS Code:")
print(result.css)
print("\nMetadata:")
print(result.metadata)
```

### Save to File

```python
import os
from src.html_generator import HTMLGenerator

generator = HTMLGenerator()
result = generator.generate(
    "Create a modern blog homepage",
    page_type="blog"
)

# Create complete HTML file
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

filename = os.path.join(output_dir, "blog.html")

# Combine HTML and CSS
html_with_css = result.html.replace(
    "</head>",
    f"<style>\n{result.css}\n</style>\n</head>"
)

with open(filename, "w", encoding="utf-8") as f:
    f.write(html_with_css)

print(f"File saved to {filename}")
```

### Batch Generation

```python
from src.html_generator import HTMLGenerator

generator = HTMLGenerator()

requirements = [
    ("Create a portfolio website", "portfolio"),
    ("Design a landing page for SaaS", "landing"),
    ("Build a blog homepage", "blog"),
    ("Create a dashboard interface", "dashboard"),
]

for requirement, page_type in requirements:
    result = generator.generate(requirement, page_type)
    
    # Save each result
    filename = f"output/{page_type}.html"
    with open(filename, "w") as f:
        f.write(result.html)
    
    print(f"Generated {page_type} page")
```

## Gradio Interface Usage

### Launch Application

```python
# Run the app
python src/app.py

# Access at http://localhost:7860
```

### Using the Interface

1. **Select Page Type**: Choose from dropdown (landing, portfolio, blog, etc.)
2. **Enter Description**: Type or paste detailed requirements
3. **Generate**: Click "Generate Page" button
4. **Preview**: View the generated page in real-time
5. **Export**: Save to HTML file with custom filename

## Advanced Customization

### Create Custom Template

```python
from src.html_generator import HTMLGenerator, GeneratedPage

class Customized HTMLGenerator(HTMLGenerator):
    def _restaurant_menu_template(self, requirement: str) -> GeneratedPage:
        html = """
        <!-- Your restaurant menu HTML -->
        """
        css = """
        /* Your restaurant menu CSS */
        """
        return GeneratedPage(html=html, css=css)

generator = CustomGenerator()
result = generator.generate(
    "Restaurant menu page",
    page_type="restaurant"
)
```

### Modify CSS Styling

Generator uses CSS variables for theming:

```css
:root {
    --primary: #3b82f6;      /* Main brand color */
    --secondary: #1f2937;    /* Dark backgrounds */
    --accent: #f59e0b;       /* Highlight color */
    --light: #f9fafb;        /* Light backgrounds */
    --text: #111827;         /* Text color */
    --transition: all 0.3s ease;
}
```

## Tips and Best Practices

### Writing Effective Prompts

**Good:**
```
Create a landing page with a hero section containing a headline, 
subheading, and CTA button. Include a features section with 3 cards 
highlighting key benefits. Use a modern blue and white color scheme 
with smooth animations.
```

**Better:**
```
Generate a SaaS landing page with:
- Hero: "Build Faster" headline with signup CTA
- 3 feature cards: Speed, Security, Scalability
- Blue (#3b82f6) primary, white backgrounds
- Hover animations on buttons and cards
- Mobile responsive
- Professional sans-serif font
```

### Responsive Design Tips

- Mobile first approach (layouts work on small screens first)
- Use CSS Grid and Flexbox for layouts
- Include all media query breakpoints
- Test at sm (480px), md (768px), lg (1200px)

### Performance Optimization

- Minimize JavaScript usage
- Keep CSS modular and avoid redundancy
- Use CSS variables for theming
- Inline CSS in generated HTML for single-file delivery
- Optimize images and use placeholders

---

**Happy page generation! 🚀**
