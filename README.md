# Financial AI Agent 📈

Autonomous Stock Research Agent powered by **LangGraph** and **Google Gemini**.
This agent fetches real-time stock data and news to generate comprehensive investment reports in Korean.

## Features
- **Real-time Data**: Fetches stock fundamentals using `yfinance`.
- **News Search**: Retrieves latest news using `Tavily API`.
- **AI Analysis**: Generates investment reports using `Gemini 1.5 Flash`.
- **Interactive UI**: Built with `Streamlit`.

## Tech Stack
- **Python 3.10+**
- **Orchestration**: LangGraph, LangChain
- **LLM**: Google Gemini (via `langchain-google-genai`)
- **Tools**: `yfinance`, `tavily-python`
- **Frontend**: Streamlit

## Installation

1. Clone the repository:
```bash
git clone https://github.com/willkim11/finance-ai-agent.git
cd finance-ai-agent
```

2. Create and activate a virtual environment:
```bash
# Windows
python -m venv .venv
.\.venv\Scripts\activate

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```
