import pdfplumber
import ollama
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_to_telegram(message):
    """Sends a message to a Telegram chat using bot API with HTML conversion."""
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    
    if not token or not chat_id or "YOUR_BOT" in token:
        print("\n[!] Telegram credentials not configured in .env file. Skipping notification.")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    
    # 1. Clean message for HTML
    clean_msg = message.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    
    # 2. Convert common AI markdown to HTML
    # Bold: **text** -> <b>text</b>
    import re
    clean_msg = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', clean_msg)
    # Bullet points: * or - at start of line -> •
    clean_msg = re.sub(r'(?m)^[* -] ', '• ', clean_msg)

    # 3. Handle length limit
    if len(clean_msg) > 4000:
        clean_msg = clean_msg[:3900] + "\n\n(Truncated...)"

    payload = {
        "chat_id": chat_id,
        "text": f"<b>📊 New Financial Summary</b>\n\n{clean_msg}",
        "parse_mode": "HTML"
    }
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("\n✅ Summary sent to Telegram successfully!")
        else:
            print(f"\n❌ Failed to send to Telegram: {response.text}")
    except Exception as e:
        print(f"\n❌ Error sending to Telegram: {e}")

def extract_text_from_pdf(pdf_path):
    """Extracts all text from the PDF."""
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def summarize_with_qwen(text, model="qwen3.5:4b"):
    """Summarizes text using Ollama with streaming and thinking disabled."""
    
    options = {
        "temperature": 0.6,
        "top_p": 0.95,
        "top_k": 20,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0, 
        "num_ctx": 16384, 
        "num_predict": 512, # Limit output length for faster generation
    }

    system_prompt = "You are a concise financial analyst. Provide a VERY BRIEF executive summary. Max 5 bullets."
    user_prompt = f"Summarize the key financial highlights and business updates from this text in 5 bullet points or less:\n\n{text[:15000]}"

    print(f"--- Sending to {model} for Summarization ---\n")
    print("--- EXECUTIVE SUMMARY ---")
    
    try:
        # Pass think=False and stream=True directly to the chat API
        stream = ollama.chat(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            options=options,
            think=False,  # Bypasses the reasoning engine
            stream=True   # Enables real-time streaming
        )
        
        full_summary = ""
        
        # Iterate over the chunks as they are generated
        for chunk in stream:
            content = chunk['message']['content']
            # Print without a newline, and force the terminal to flush the buffer
            print(content, end='', flush=True) 
            full_summary += content
            
        print("\n") # Add a final newline when the stream is completely finished
        return full_summary

    except Exception as e:
        error_msg = f"Error during summarization: {e}"
        print(f"\n{error_msg}")
        return error_msg

if __name__ == "__main__":
    pdf_file = "earnings.pdf"
    
    if os.path.exists(pdf_file):
        print(f"Reading {pdf_file}...")
        text = extract_text_from_pdf(pdf_file)
        print(f"Extracted {len(text)} characters.")
        
        if text.strip():
            summary = summarize_with_qwen(text)
            # Send final summary to Telegram
            send_to_telegram(summary)
        else:
            print("No text found in PDF.")
    else:
        print(f"File {pdf_file} not found. Please ensure it is in the same folder.")
