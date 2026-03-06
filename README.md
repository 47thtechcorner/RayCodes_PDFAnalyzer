# 📊 PDF Financial Analyzer & Summarizer

A local-first, privacy-focused tool that extracts financial data and generates executive summaries from large PDFs (transcripts, annual reports) using the **Qwen 3.5 4B** model via **Ollama**.

## 🚀 Features
- **Fast PDF Extraction**: Uses `pdfplumber` for robust text parsing.
- **Local AI Analysis**: Queries a local Qwen 3.5 4B model (using the chat API and `/no_think` for speed).
- **Telegram Integration**: Automatically sends the final summary to your mobile device via a Telegram Bot.
- **Rich Formatting**: Automatically converts AI-generated Markdown into Telegram-compatible HTML (bold text, clean bullets).
- **One-Click Runner**: Simple `.bat` file for Windows users.

## 🛠️ Installation & Setup

1. **Install Ollama**:
   Download from [ollama.com](https://ollama.com) and pull the required model:
   ```bash
   ollama pull qwen3.5:4b
   ```

2. **Install Python Dependencies**:
   ```bash
   pip install pdfplumber ollama python-dotenv requests
   ```

3. **Configure Settings**:
   Edit the `.env` file in the project folder with your Telegram credentials:
   ```env
   TELEGRAM_BOT_TOKEN=your_bot_token
   TELEGRAM_CHAT_ID=your_chat_id
   ```

## 📈 How to Use

1. **Place your PDF**: Save your document as `earnings.pdf` in the project folder.
2. **Run the Script**:
   - Double-click `run_summarizer.bat` 
   - OR run `python summarizer.py` in your terminal.
3. **Check Results**: Watch the stream in your terminal and wait for the "Summary sent to Telegram" confirmation.

## 🛠️ Key Technical Details
- **AI Model**: Qwen 3.5 4B (Instruct)
- **Parameters**: 
  - `temperature`: 0.6 (Precise but natural)
  - `num_predict`: 512 (FastHard cutoff for brevity)
  - `think`: False (Bypasses reasoning engine for instant output)
- **Formatted Output**: The script identifies `**bold**` text and bullet points to ensure a premium look in Telegram.

## 🔮 Future Roadmap & Ideas

### 1. 🤖 Automation & Scheduling
- **Watchdog Folder**: Setup a "Watchdog" script that monitors a folder and automatically analyzes any new PDF dropped in.
- **Windows Task Scheduler**: Schedule the script to run every Monday at 9 AM to check for new reports.

### 2. 📡 Automated Sourcing
- **Stock Scrapers**: Integrate with APIs or scrapers to automatically download the latest earnings call transcripts when a company releases them.
- **RSS Integration**: Trigger an analysis whenever a new SEC filing is detected.

### 3. 📊 Advanced Analytics
- **Multi-PDF Comparison**: Analyze the last 4 quarters of transcripts and summarize the *trends* between them.
- **Sentiment Scoring**: Track management sentiment over time across different fiscal years.
