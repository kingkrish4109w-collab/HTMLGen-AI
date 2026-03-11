"""
HTML Quick-Styler Gradio Application
Main interface for generating responsive HTML pages using IBM Granite AI
"""

import gradio as gr
from html_generator import HTMLGenerator, GeneratedPage
from datetime import datetime
import os
from typing import Tuple


# Initialize the HTML Generator
generator = HTMLGenerator()


def generate_page(
    user_requirement: str,
    page_type: str = "general",
    include_js: bool = False
) -> Tuple[str, str, str]:
    """
    Generate HTML and CSS based on user requirements
    
    Args:
        user_requirement: Description of what the user wants
        page_type: Type of page to generate
        include_js: Whether to include JavaScript code
        
    Returns:
        Tuple of (html_code, css_code, javascript_code)
    """
    
    if not user_requirement.strip():
        return ("", "", "Please enter a description of the webpage you want to create.")
    
    try:
        # Generate the page
        result: GeneratedPage = generator.generate(user_requirement, page_type)
        
        js_code = result.javascript if include_js else ""
        
        return (result.html, result.css, js_code)
        
    except Exception as e:
        error_msg = f"Error generating page: {str(e)}"
        return ("", "", error_msg)


def preview_html(html: str) -> str:
    """Create a preview of the generated HTML"""
    if not html:
        return "<p>No HTML to preview. Generate a page first.</p>"
    return html


def export_to_file(html: str, css: str, js: str, filename: str = "index") -> str:
    """
    Export generated code as HTML file
    
    Args:
        html: HTML code
        css: CSS code
        js: JavaScript code
        filename: Name of the file to create
        
    Returns:
        Status message
    """
    
    if not html:
        return "No HTML to export. Generate a page first."
    
    # Ensure filename is safe
    filename = filename.replace(" ", "_").replace("/", "_")
    if not filename.endswith(".html"):
        filename += ".html"
    
    # Create output directory if it doesn't exist
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    
    # Combine HTML, CSS, and JavaScript
    full_html = html
    
    if css:
        # Inject CSS into HTML
        css_tag = f"\n    <style>\n{css}\n    </style>"
        full_html = full_html.replace("</head>", f"{css_tag}\n</head>")
    
    if js:
        # Inject JavaScript into HTML
        js_tag = f"\n    <script>\n{js}\n    </script>"
        full_html = full_html.replace("</body>", f"{js_tag}\n</body>")
    
    # Write to file
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(full_html)
    
    return f"✓ File exported successfully!\nLocation: {filepath}"


def create_interface():
    """Create the Gradio interface"""
    
    with gr.Blocks(title="HTML Quick-Styler") as demo:
        gr.Markdown("""
        # 🎨 HTML Quick-Styler
        ## AI-Powered Responsive Web Page Generator
        
        Create professional, responsive web pages in seconds using IBM Granite AI.
        Simply describe what you want, and our AI generates semantic HTML, modern CSS, 
        and responsive layouts automatically.
        """)
        
        with gr.Tabs():
            # Main Generation Tab
            with gr.TabItem("🚀 Generate", id="generate"):
                with gr.Row():
                    with gr.Column(scale=1):
                        gr.Markdown("### 📝 Configuration")
                        
                        page_type = gr.Dropdown(
                            choices=["general", "landing", "portfolio", "blog", "dashboard"],
                            value="general",
                            label="Page Type",
                            info="Select the type of webpage to generate"
                        )
                        
                        include_js = gr.Checkbox(
                            value=False,
                            label="Include JavaScript",
                            info="Generate interactive JavaScript code"
                        )
                        
                    with gr.Column(scale=2):
                        gr.Markdown("### 💬 Your Requirements")
                        
                        user_input = gr.Textbox(
                            label="Describe Your Webpage",
                            placeholder="E.g., 'Create a modern landing page for a tech startup with a hero section, features grid, and CTA button'",
                            lines=4,
                            max_lines=8
                        )
                        
                generate_btn = gr.Button("🚀 Generate Page", variant="primary", size="lg")
                
                with gr.Row():
                    with gr.Column():
                        gr.Markdown("### 📄 HTML Code")
                        html_output = gr.Code(
                            language="html",
                            label="Generated HTML",
                            interactive=False
                        )
                    
                    with gr.Column():
                        gr.Markdown("### 🎨 CSS Code")
                        css_output = gr.Code(
                            language="css",
                            label="Generated CSS",
                            interactive=False
                        )
                
                with gr.Row():
                    js_output = gr.Code(
                        language="javascript",
                        label="Generated JavaScript",
                        interactive=False
                    )
            
            # JavaScript Editor Tab
            with gr.TabItem("⚡ JavaScript Editor", id="js_editor"):
                gr.Markdown("### 🛠️ JavaScript Code Editor")
                gr.Markdown("Edit and enhance your JavaScript code. The generated JS will be loaded here automatically.")
                
                js_editor = gr.Code(
                    language="javascript",
                    label="JavaScript Editor",
                    interactive=True,
                    lines=25,
                    value="// Generated JavaScript will appear here\n// You can edit and enhance it\n\nconsole.log('JavaScript loaded successfully!');\n"
                )
                
                with gr.Row():
                    run_js_btn = gr.Button("▶️ Run JavaScript", variant="secondary")
                    clear_js_btn = gr.Button("🗑️ Clear Code", variant="secondary")
                    copy_js_btn = gr.Button("📋 Copy Code", variant="secondary")
                
                js_console = gr.Textbox(
                    label="Console Output",
                    interactive=False,
                    lines=8,
                    placeholder="JavaScript execution results will appear here..."
                )
            
            # Export Tab
            with gr.TabItem("📤 Export", id="export"):
                gr.Markdown("### 🌍 Export Your Project")
                
                with gr.Row():
                    with gr.Column(scale=1):
                        gr.Markdown("#### 💾 Export Settings")
                        
                        export_filename = gr.Textbox(
                            value="my-website",
                            label="📁 Project Name",
                            info="Choose a name for your project"
                        )
                        
                        export_format = gr.Radio(
                            choices=["Single HTML File", "Separate Files (HTML/CSS/JS)"],
                            value="Single HTML File",
                            label="📦 Export Format"
                        )
                        
                        export_btn = gr.Button("💾 Export Project", variant="primary", size="lg")
                        
                    with gr.Column(scale=2):
                        gr.Markdown("#### 📋 Export Status")
                        export_status = gr.Textbox(
                            label="Status",
                            interactive=False,
                            lines=5
                        )
            
            # Preview Tab
            with gr.TabItem("👁️ Preview", id="preview"):
                gr.Markdown("### 🌟 Live Preview")
                gr.Markdown("See how your generated webpage looks in real-time.")
                
                preview_output = gr.HTML(height=600)
        
        # Event handlers
        generate_btn.click(
            fn=generate_page,
            inputs=[user_input, page_type, include_js],
            outputs=[html_output, css_output, js_output]
        ).then(
            fn=lambda js: js if js else "// No JavaScript generated\n// Enable 'Include JavaScript' to generate interactive code",
            inputs=[js_output],
            outputs=[js_editor]
        ).then(
            fn=preview_html,
            inputs=[html_output],
            outputs=[preview_output]
        )
        
        export_btn.click(
            fn=export_to_file,
            inputs=[html_output, css_output, js_editor, export_filename],
            outputs=[export_status]
        )
        
        run_js_btn.click(
            fn=lambda code: f"JavaScript Code:\n{code}\n\nNote: JavaScript testing in browser required for full functionality.",
            inputs=[js_editor],
            outputs=[js_console]
        )
        
        clear_js_btn.click(
            fn=lambda: "// JavaScript editor cleared\nconsole.log('Ready for new code!');",
            outputs=[js_editor]
        )
        
        copy_js_btn.click(
            fn=lambda code: f"JavaScript code copied to clipboard:\n\n{code}",
            inputs=[js_editor],
            outputs=[js_console]
        )
        
        # Add footer
        gr.Markdown("""
        ---
        **HTML Quick-Styler** | Powered by IBM Granite 3.3 2B Instruct | Built with Gradio
        
        > Create professional, responsive web pages without advanced coding or design skills.
        """)
    
    return demo


if __name__ == "__main__":
    # Create and launch the interface
    interface = create_interface()
    interface.launch(
        share=os.getenv("SHARE", "False").lower() == "true",
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860"))
    )
