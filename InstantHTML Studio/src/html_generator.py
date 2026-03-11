"""
HTML and CSS Generator using IBM Granite 3.3 2B Instruct
Generates semantic HTML, modern CSS styling, and responsive layouts
"""

import os
import json
from typing import Dict, Tuple, Optional
from pydantic import BaseModel
import requests
from dotenv import load_dotenv

load_dotenv()


class GeneratedPage(BaseModel):
    """Model for generated page output"""
    html: str
    css: str
    javascript: str = ""
    metadata: Dict = {}


class HTMLGenerator:
    """Generate semantic HTML and CSS using IBM Granite AI"""
    
    def __init__(self, api_url: Optional[str] = None, api_key: Optional[str] = None):
        self.api_url = api_url or os.getenv("GRANITE_API_URL", "")
        self.api_key = api_key or os.getenv("GRANITE_API_KEY", "")
        self.model = "ibm/granite-3.3-2b-instruct"
        
    def _build_prompt(self, user_requirement: str, page_type: str = "general") -> str:
        """Build a detailed prompt for the Granite model"""
        
        system_prompt = """You are an expert web developer and UI/UX designer. 
Generate professional, modern, and fully responsive HTML and CSS based on user requirements.

REQUIREMENTS:
1. Generate semantic HTML5 with proper structure
2. Create modern, clean CSS with responsive design using Flexbox/Grid
3. Include mobile-first approach
4. Ensure accessibility (ARIA labels, semantic tags)
5. Use CSS variables for theming
6. Include hover effects and transitions
7. Optimize for readability and performance

OUTPUT FORMAT (return only valid JSON):
{
  "html": "<complete semantic HTML structure>",
  "css": "<complete CSS styling>",
  "javascript": "<optional vanilla JS for interactivity>",
  "metadata": {
    "colors": ["primary", "secondary", "accent"],
    "fonts": ["font names used"],
    "responsive_breakpoints": ["sm", "md", "lg"],
    "features": ["list of features implemented"]
  }
}"""
        
        user_prompt = f"""Generate a professional {page_type} webpage based on this requirement:

{user_requirement}

Include:
- Semantic HTML5 structure
- Modern CSS with responsive design
- Professional color scheme
- Smooth animations and transitions
- Mobile-optimized layout
- Accessibility features

Return ONLY valid JSON with html, css, javascript, and metadata fields."""
        
        return f"{system_prompt}\n\nUser Request:\n{user_prompt}"
    
    def generate(self, user_requirement: str, page_type: str = "general") -> GeneratedPage:
        """
        Generate HTML and CSS from user requirements using Granite model
        
        Args:
            user_requirement: Description of the webpage needed
            page_type: Type of page (landing, portfolio, blog, dashboard, etc.)
            
        Returns:
            GeneratedPage with html, css, and metadata
        """
        
        try:
            prompt = self._build_prompt(user_requirement, page_type)
            
            if not self.api_url or not self.api_key:
                return self._generate_fallback(user_requirement, page_type)
            
            response = requests.post(
                f"{self.api_url}/generate",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "max_tokens": 4096,
                    "temperature": 0.7
                },
                timeout=30
            )
            
            if response.status_code == 200:
                content = response.json().get("result", "")
                return self._parse_response(content)
            else:
                return self._generate_fallback(user_requirement, page_type)
                
        except Exception as e:
            print(f"Error calling Granite API: {e}")
            return self._generate_fallback(user_requirement, page_type)
    
    def _parse_response(self, content: str) -> GeneratedPage:
        """Parse JSON response from Granite model"""
        try:
            # Extract JSON from response
            json_start = content.find("{")
            json_end = content.rfind("}") + 1
            if json_start >= 0 and json_end > json_start:
                json_str = content[json_start:json_end]
                data = json.loads(json_str)
                return GeneratedPage(**data)
        except (json.JSONDecodeError, ValueError) as e:
            print(f"Error parsing response: {e}")
        
        return GeneratedPage(
            html="<p>Unable to parse response</p>",
            css="",
            metadata={"error": "Parsing failed"}
        )
    
    def _generate_fallback(self, user_requirement: str, page_type: str) -> GeneratedPage:
        """Generate a fallback template when API is unavailable"""
        
        fallback_templates = {
            "landing": self._landing_page_template,
            "portfolio": self._portfolio_template,
            "blog": self._blog_template,
            "dashboard": self._dashboard_template,
            "general": self._general_template
        }
        
        template_func = fallback_templates.get(page_type, self._general_template)
        return template_func(user_requirement)
    
    def _landing_page_template(self, requirement: str) -> GeneratedPage:
        """Generate a landing page template"""
        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Professional Landing Page</title>
</head>
<body>
    <header class="navbar">
        <div class="container">
            <div class="logo">Brand</div>
            <nav class="nav-links">
                <a href="#features">Features</a>
                <a href="#pricing">Pricing</a>
                <a href="#contact">Contact</a>
            </nav>
        </div>
    </header>

    <section class="hero">
        <div class="container">
            <h1>Professional Web Solutions</h1>
            <p>Create stunning responsive webpages with AI-powered technology</p>
            <button class="cta-button">Get Started</button>
        </div>
    </section>

    <section id="features" class="features">
        <div class="container">
            <h2>Key Features</h2>
            <div class="features-grid">
                <div class="feature-card">
                    <h3>Responsive Design</h3>
                    <p>Works perfectly on all devices</p>
                </div>
                <div class="feature-card">
                    <h3>Modern Styling</h3>
                    <p>Clean and professional appearance</p>
                </div>
                <div class="feature-card">
                    <h3>Fast Performance</h3>
                    <p>Optimized for speed and efficiency</p>
                </div>
            </div>
        </div>
    </section>

    <footer>
        <p>&copy; 2026 Professional Design. All rights reserved.</p>
    </footer>
</body>
</html>"""
        
        css = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

:root {
    --primary: #3b82f6;
    --secondary: #1f2937;
    --accent: #f59e0b;
    --light: #f9fafb;
    --text: #111827;
    --transition: all 0.3s ease;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
    color: var(--text);
    line-height: 1.6;
    background-color: #ffffff;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

/* Header and Navigation */
.navbar {
    background: var(--secondary);
    color: white;
    padding: 1rem 0;
    position: sticky;
    top: 0;
    z-index: 1000;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.navbar .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.navbar .logo {
    font-size: 1.5rem;
    font-weight: bold;
}

.nav-links {
    display: flex;
    gap: 2rem;
}

.nav-links a {
    color: white;
    text-decoration: none;
    transition: var(--transition);
}

.nav-links a:hover {
    color: var(--accent);
}

/* Hero Section */
.hero {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    color: white;
    padding: 6rem 0;
    text-align: center;
}

.hero h1 {
    font-size: 3rem;
    margin-bottom: 1rem;
    animation: slideDown 0.6s ease;
}

.hero p {
    font-size: 1.25rem;
    margin-bottom: 2rem;
    opacity: 0.9;
}

.cta-button {
    background: var(--accent);
    color: white;
    border: none;
    padding: 12px 30px;
    font-size: 1rem;
    border-radius: 50px;
    cursor: pointer;
    transition: var(--transition);
    font-weight: 600;
}

.cta-button:hover {
    transform: scale(1.05);
    box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4);
}

/* Features Section */
.features {
    padding: 4rem 0;
    background: var(--light);
}

.features h2 {
    text-align: center;
    font-size: 2.5rem;
    margin-bottom: 3rem;
}

.features-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
}

.feature-card {
    background: white;
    padding: 2rem;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    transition: var(--transition);
}

.feature-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 16px rgba(0,0,0,0.15);
}

.feature-card h3 {
    color: var(--primary);
    margin-bottom: 0.5rem;
}

/* Footer */
footer {
    background: var(--secondary);
    color: white;
    text-align: center;
    padding: 2rem;
    margin-top: 4rem;
}

/* Animations */
@keyframes slideDown {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Responsive Design */
@media (max-width: 768px) {
    .nav-links {
        gap: 1rem;
        font-size: 0.9rem;
    }
    
    .hero h1 {
        font-size: 2rem;
    }
    
    .hero p {
        font-size: 1rem;
    }
    
    .features h2 {
        font-size: 1.8rem;
    }
    
    .features-grid {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 480px) {
    .navbar .logo {
        font-size: 1.2rem;
    }
    
    .nav-links {
        gap: 0.5rem;
        font-size: 0.8rem;
    }
    
    .hero {
        padding: 3rem 0;
    }
    
    .hero h1 {
        font-size: 1.5rem;
    }
}
"""
        
        js = """// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add scroll effect to navbar
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.style.background = 'rgba(31, 41, 55, 0.95)';
        navbar.style.backdropFilter = 'blur(10px)';
    } else {
        navbar.style.background = 'var(--secondary)';
        navbar.style.backdropFilter = 'none';
    }
});

// CTA button click effect
document.querySelector('.cta-button').addEventListener('click', function() {
    this.style.transform = 'scale(0.95)';
    setTimeout(() => {
        this.style.transform = 'scale(1)';
        alert('Thank you for your interest! This is a demo button.');
    }, 150);
});

// Animate feature cards on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

document.querySelectorAll('.feature-card').forEach(card => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(20px)';
    card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(card);
});"""
        
        return GeneratedPage(
            html=html,
            css=css,
            javascript=js,
            metadata={
                "type": "landing_page",
                "colors": ["primary", "secondary", "accent"],
                "fonts": ["system fonts"],
                "responsive_breakpoints": ["sm: 480px", "md: 768px", "lg: 1200px"],
                "features": ["hero section", "feature cards", "navigation", "cta button", "smooth scrolling", "scroll animations"]
            }
        )
    
    def _portfolio_template(self, requirement: str) -> GeneratedPage:
        """Generate a portfolio template"""
        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Portfolio</title>
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <div class="logo">Portfolio</div>
            <ul class="nav-menu">
                <li><a href="#about">About</a></li>
                <li><a href="#projects">Projects</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
        </div>
    </nav>

    <section id="about" class="hero">
        <div class="container">
            <h1>Welcome to My Portfolio</h1>
            <p>Creative professional showcasing innovative work</p>
        </div>
    </section>

    <section id="projects" class="projects">
        <div class="container">
            <h2>Featured Projects</h2>
            <div class="project-grid">
                <div class="project-item">
                    <img src="https://via.placeholder.com/300x200" alt="Project 1">
                    <h3>Project Title</h3>
                    <p>Brief project description</p>
                </div>
                <div class="project-item">
                    <img src="https://via.placeholder.com/300x200" alt="Project 2">
                    <h3>Project Title</h3>
                    <p>Brief project description</p>
                </div>
                <div class="project-item">
                    <img src="https://via.placeholder.com/300x200" alt="Project 3">
                    <h3>Project Title</h3>
                    <p>Brief project description</p>
                </div>
            </div>
        </div>
    </section>

    <footer id="contact">
        <p>Get in touch: contact@example.com</p>
    </footer>
</body>
</html>"""
        
        css = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

:root {
    --primary: #2d3748;
    --accent: #48bb78;
    --light: #f7fafc;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    color: #2d3748;
    line-height: 1.6;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

.navbar {
    background: var(--primary);
    color: white;
    padding: 1rem 0;
}

.navbar .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.nav-menu {
    display: flex;
    list-style: none;
    gap: 2rem;
}

.nav-menu a {
    color: white;
    text-decoration: none;
    transition: color 0.3s;
}

.nav-menu a:hover {
    color: var(--accent);
}

.hero {
    background: linear-gradient(135deg, var(--primary), var(--accent));
    color: white;
    padding: 8rem 0;
    text-align: center;
}

.hero h1 {
    font-size: 3rem;
    margin-bottom: 1rem;
}

.projects {
    padding: 4rem 0;
    background: var(--light);
}

.projects h2 {
    text-align: center;
    font-size: 2.5rem;
    margin-bottom: 3rem;
    color: var(--primary);
}

.project-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 2rem;
}

.project-item {
    background: white;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    transition: transform 0.3s;
}

.project-item:hover {
    transform: translateY(-10px);
}

.project-item img {
    width: 100%;
    height: 200px;
    object-fit: cover;
}

.project-item h3,
.project-item p {
    padding: 0 1rem;
}

.project-item h3 {
    color: var(--primary);
    margin-top: 1rem;
}

.project-item p {
    padding-bottom: 1rem;
    color: #718096;
}

footer {
    background: var(--primary);
    color: white;
    text-align: center;
    padding: 2rem;
}

@media (max-width: 768px) {
    .hero h1 {
        font-size: 2rem;
    }
    
    .project-grid {
        grid-template-columns: 1fr;
    }
}
"""
        
        js = """// Smooth scrolling for navigation
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

// Project hover effects
document.querySelectorAll('.project-item').forEach(item => {
    item.addEventListener('mouseenter', function() {
        this.style.transform = 'scale(1.05)';
        this.style.boxShadow = '0 10px 20px rgba(0,0,0,0.2)';
    });
    
    item.addEventListener('mouseleave', function() {
        this.style.transform = 'scale(1)';
        this.style.boxShadow = '0 5px 10px rgba(0,0,0,0.1)';
    });
});

// Add scroll animations
const observerOptions = {
    threshold: 0.1
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

document.querySelectorAll('.project-item').forEach(item => {
    item.style.opacity = '0';
    item.style.transform = 'translateY(30px)';
    item.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(item);
});"""
        
        return GeneratedPage(
            html=html,
            css=css,
            javascript=js,
            metadata={
                "type": "portfolio",
                "colors": ["primary", "accent"],
                "features": ["project grid", "responsive layout", "hover effects", "smooth scrolling"]
            }
        )
    
    def _blog_template(self, requirement: str) -> GeneratedPage:
        """Generate a blog template"""
        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blog</title>
</head>
<body>
    <header class="blog-header">
        <h1>My Blog</h1>
        <p>Thoughts, insights, and stories</p>
    </header>

    <main class="container">
        <article class="blog-post">
            <h2>Blog Post Title</h2>
            <div class="post-meta">By Author | March 5, 2026</div>
            <p>Engaging blog content goes here. Write about your expertise, experiences, and insights.</p>
            <a href="#" class="read-more">Read More →</a>
        </article>
    </main>

    <footer>
        <p>&copy; 2026 My Blog. All rights reserved.</p>
    </footer>
</body>
</html>"""
        
        css = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Georgia, serif;
    color: #333;
    background: #f5f5f5;
}

.blog-header {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    padding: 4rem 0;
    text-align: center;
}

.blog-header h1 {
    font-size: 3rem;
    margin-bottom: 0.5rem;
}

.container {
    max-width: 800px;
    margin: 0 auto;
    padding: 0 20px;
}

.blog-post {
    background: white;
    padding: 2rem;
    margin: 2rem 0;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.blog-post h2 {
    color: #333;
    margin-bottom: 1rem;
    font-size: 2rem;
}

.post-meta {
    color: #888;
    font-size: 0.9rem;
    margin-bottom: 1rem;
    border-bottom: 1px solid #eee;
    padding-bottom: 1rem;
}

.blog-post p {
    line-height: 1.8;
    margin-bottom: 1rem;
}

.read-more {
    color: #667eea;
    text-decoration: none;
    font-weight: bold;
    transition: 0.3s;
}

.read-more:hover {
    color: #764ba2;
}

footer {
    background: #333;
    color: white;
    text-align: center;
    padding: 2rem;
    margin-top: 4rem;
}

@media (max-width: 768px) {
    .blog-header h1 {
        font-size: 2rem;
    }
    
    .container {
        padding: 0 15px;
    }
}
"""
        
        js = """// Search functionality
const searchInput = document.querySelector('.search-input');
const blogPosts = document.querySelectorAll('.blog-post');

if (searchInput) {
    searchInput.addEventListener('input', function() {
        const searchTerm = this.value.toLowerCase();
        
        blogPosts.forEach(post => {
            const title = post.querySelector('h2').textContent.toLowerCase();
            const content = post.querySelector('p').textContent.toLowerCase();
            
            if (title.includes(searchTerm) || content.includes(searchTerm)) {
                post.style.display = 'block';
            } else {
                post.style.display = 'none';
            }
        });
    });
}

// Read more functionality
document.querySelectorAll('.read-more').forEach(link => {
    link.addEventListener('click', function(e) {
        e.preventDefault();
        const post = this.closest('.blog-post');
        const content = post.querySelector('p');
        
        if (content.style.maxHeight) {
            content.style.maxHeight = null;
            this.textContent = 'Read More';
        } else {
            content.style.maxHeight = content.scrollHeight + 'px';
            this.textContent = 'Read Less';
        }
    });
});

// Smooth scrolling for navigation
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});"""
        
        return GeneratedPage(
            html=html,
            css=css,
            javascript=js,
            metadata={
                "type": "blog",
                "colors": ["primary", "secondary"],
                "fonts": ["Georgia"],
                "features": ["blog posts", "clean typography", "search functionality", "read more toggle"]
            }
        )
    
    def _dashboard_template(self, requirement: str) -> GeneratedPage:
        """Generate a dashboard template"""
        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard</title>
</head>
<body>
    <div class="dashboard">
        <aside class="sidebar">
            <h2>Dashboard</h2>
            <nav>
                <a href="#" class="active">Overview</a>
                <a href="#">Analytics</a>
                <a href="#">Settings</a>
            </nav>
        </aside>

        <main class="content">
            <header class="top-bar">
                <h1>Welcome</h1>
                <div class="user-menu">User Menu</div>
            </header>

            <section class="widgets">
                <div class="widget">
                    <h3>Metric 1</h3>
                    <div class="value">1,234</div>
                </div>
                <div class="widget">
                    <h3>Metric 2</h3>
                    <div class="value">5,678</div>
                </div>
                <div class="widget">
                    <h3>Metric 3</h3>
                    <div class="value">9,012</div>
                </div>
            </section>
        </main>
    </div>
</body>
</html>"""
        
        css = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    background: #f0f2f5;
}

.dashboard {
    display: flex;
    height: 100vh;
}

.sidebar {
    width: 250px;
    background: #2c3e50;
    color: white;
    padding: 2rem;
}

.sidebar h2 {
    margin-bottom: 2rem;
    font-size: 1.5rem;
}

.sidebar nav {
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.sidebar a {
    color: #bdc3c7;
    text-decoration: none;
    padding: 0.5rem 1rem;
    border-radius: 4px;
    transition: all 0.3s;
}

.sidebar a:hover,
.sidebar a.active {
    background: #34495e;
    color: white;
}

.content {
    flex: 1;
    overflow-y: auto;
}

.top-bar {
    background: white;
    padding: 2rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.widgets {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
    padding: 2rem;
}

.widget {
    background: white;
    padding: 2rem;
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.widget h3 {
    color: #7f8c8d;
    font-size: 0.9rem;
    margin-bottom: 1rem;
}

.widget .value {
    font-size: 2rem;
    color: #2c3e50;
    font-weight: bold;
}

@media (max-width: 768px) {
    .dashboard {
        flex-direction: column;
    }
    
    .sidebar {
        width: 100%;
        display: flex;
        gap: 1rem;
    }
    
    .sidebar nav {
        flex-direction: row;
    }
}
"""
        
        return GeneratedPage(
            html=html,
            css=css,
            metadata={
                "type": "dashboard",
                "colors": ["primary", "secondary"],
                "features": ["sidebar navigation", "widgets", "responsive grid"]
            }
        )
    
    def _general_template(self, requirement: str) -> GeneratedPage:
        """Generate a general purpose template"""
        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Professional Page</title>
</head>
<body>
    <header>
        <div class="container">
            <h1>Welcome</h1>
        </div>
    </header>

    <main class="container">
        <section>
            <h2>Content Section</h2>
            <p>Your content goes here.</p>
        </section>
    </main>

    <footer>
        <p>&copy; 2026. All rights reserved.</p>
    </footer>
</body>
</html>"""
        
        css = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    color: #333;
    line-height: 1.6;
}

.container {
    max-width: 1000px;
    margin: 0 auto;
    padding: 0 20px;
}

header {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    padding: 3rem 0;
}

header h1 {
    font-size: 2.5rem;
}

main {
    padding: 3rem 0;
    min-height: 60vh;
}

main h2 {
    color: #667eea;
    margin-bottom: 1rem;
}

footer {
    background: #333;
    color: white;
    text-align: center;
    padding: 2rem;
    margin-top: 3rem;
}

@media (max-width: 768px) {
    .container {
        padding: 0 15px;
    }
    
    header h1 {
        font-size: 1.8rem;
    }
}
"""
        
        js = """// Basic interactivity
document.addEventListener('DOMContentLoaded', function() {
    // Add click effect to buttons
    const buttons = document.querySelectorAll('button, .btn');
    buttons.forEach(button => {
        button.addEventListener('click', function() {
            this.style.transform = 'scale(0.95)';
            setTimeout(() => {
                this.style.transform = 'scale(1)';
            }, 150);
        });
    });
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
    
    // Add fade-in animation on scroll
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    });
    
    document.querySelectorAll('section, .card').forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });
});"""
        
        return GeneratedPage(
            html=html,
            css=css,
            javascript=js,
            metadata={
                "type": "general",
                "responsive": True,
                "features": ["basic interactivity", "smooth scrolling", "animations"]
            }
        )
