# 🚀 Quick Launch Dashboard

A handy desktop utility that provides one-click access to your most-used websites and AI assistants, eliminating the need to type URLs or search for links.

*✨ Built for convenience - because sometimes you just want to get there faster!*

## ✨ Features

- **Quick Website Access** - One-click buttons for popular sites (Google, YouTube, Wikipedia, Amazon, GitHub)
- **Custom Website Launcher** - Type any website name and go directly to `.com` version
- **AI Assistant Hub** - Quick access to 6 major AI chatbots (GPT-4, Gemini, Llama, Mistral, Perplexity, Qwen)
- **Smart UI** - Disabled chat button until AI model is selected
- **Clean Interface** - Dark theme with intuitive layout

## 🛠️ Tech Stack

- **Python 3** - Core programming language
- **Tkinter** - GUI framework
- **Webbrowser** - Built-in URL opening
- **PIL (Pillow)** - Image handling for the AI assistant graphic

## 🚀 Installation & Usage

### Prerequisites
```bash
pip install pillow
```

Running the Application

```bash
python quick_launch_dashboard.py
```

🎯 How It Works

Quick Website Access

1. Select from dropdown: Google, YouTube, Wikipedia, Amazon, GitHub
2. Click "OPEN" to instantly launch the website

Custom Website Launcher

1. Enter any website name (e.g., "facebook", "twitter", "netflix")
2. Click "Go to website" to open https://websitename.com/

AI Assistant Hub

1. Choose from 6 AI models in the dropdown
2. Button activates automatically when model is selected
3. Click "Chat with AI" to open the selected AI chat interface

🎨 Interface Sections

1. AI Assistant Graphic - Visual representation of the helper
2. Quick Website Launcher - Pre-defined popular sites
3. Custom Website Entry - Any website quick access
4. AI Model Selector - Six major AI chat platforms

🔧 Supported AI Platforms

· GPT-4 → chatgpt.com
· Gemini 2.5 Pro → aistudio.google.com
· Llama 3.1 → meta.ai
· Mistral AI → chat.mistral.ai
· Perplexity → perplexity.ai
· Qwen 2.5-Max → chat.qwen.ai

💡 Technical Implementation

Smart URL Management

```python
urls = {
    "GPT-4": "https://chatgpt.com/",
    "Gemini 2.5 Pro": "https://aistudio.google.com/prompts/new_chat",
    # ... more AI platforms
}
```

Dynamic Button States

```python
def model_selected(event):
    if models.get() != "Choose Model":
        chat_button.config(state=ACTIVE)  # Enable only when ready
```

Flexible Website Launcher

```python
def search():
    website_name = entry.get()
    webbrowser.open(f"https://{website_name}.com/")
```

🌟 Why This is Useful

· Saves Time - No more typing full URLs
· Reduces Friction - One-click access to frequently used sites
· Organized Access - All your AI tools in one place
· Customizable - Easy to add more websites or AI platforms

🤝 Contributing

Easy to extend by:

· Adding more pre-defined websites
· Including more AI platforms
· Adding website favicons
· Implementing recently used list
· Adding search functionality

From daily browsing to AI conversations - Making digital navigation effortless and efficient! ⚡