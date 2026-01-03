# Browser Operator - Gemini Computer Use Browser Automation

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Playwright](https://img.shields.io/badge/Playwright-Latest-green.svg)
![Gemini](https://img.shields.io/badge/Gemini-Computer%20Use-orange.svg)

Google Gemini Computer Use APIを使用したブラウザ自動化ツール。自然言語でブラウザを操作し、人間のように認識されます。

A browser automation tool using Google Gemini Computer Use API. Control browsers with natural language while appearing human-like.

## ✨ Features / 特徴

- 🤖 **AI-Powered** - Gemini 2.5 Computer Use APIによる視覚的なブラウザ操作
- 🌐 **Real Browser** - VM不要、実際のChromiumブラウザで動作
- 🕵️ **Stealth Mode** - Bot検出を回避する高度なステルス機能
- 🚀 **Easy Setup** - ワンコマンドでセットアップ完了
- 🔧 **Extensible** - カスタムアクションの追加が容易

## 🚀 Quick Start / クイックスタート

### Prerequisites / 前提条件

- Python 3.9+
- Google Gemini API Key ([Get it here](https://aistudio.google.com/app/apikey))

### Installation / インストール

```bash
# Clone the repository
git clone https://github.com/tigeaa/browseroperater.git
cd browseroperater

# Windows
.\setup.bat

# Linux/Mac
chmod +x setup.sh
./setup.sh
```

### Set API Key / APIキー設定

```bash
# Windows (PowerShell)
$env:GOOGLE_API_KEY = "your-api-key-here"

# Windows (cmd)
set GOOGLE_API_KEY=your-api-key-here

# Linux/Mac
export GOOGLE_API_KEY="your-api-key-here"
```

### Run / 実行

```bash
# Interactive mode
python main.py

# With task
python main.py "Google検索でPlaywrightとは何か調べて"

# Demo
python demo.py
```

## 📖 Usage / 使い方

### Basic Usage / 基本的な使い方

```python
from src.agent import BrowserAgent

# Create agent
agent = BrowserAgent()

# Execute task with natural language
agent.run("Amazonでワイヤレスイヤホンを検索して、評価の高い商品を3つ教えて")
```

### Custom Configuration / カスタム設定

```python
from src.agent import BrowserAgent
from src.config import Config

config = Config(
    screen_width=1920,
    screen_height=1080,
    headless=False,  # Set True for background execution
    stealth_mode=True,
    human_like=True,
)

agent = BrowserAgent(config=config)
agent.run("Your task here")
```

## 🛡️ Stealth Features / ステルス機能

This tool includes advanced anti-detection features:

| Feature | Description |
|---------|-------------|
| WebDriver Detection | `navigator.webdriver` を undefined に設定 |
| User-Agent | HeadlessChrome を削除、リアルなUA使用 |
| WebGL Fingerprint | Vendor/Renderer をスプーフィング |
| Canvas Fingerprint | ランダムノイズを追加 |
| Mouse Movement | ベジェ曲線による自然な動き |
| Typing Speed | 可変速度でのタイピング |
| Random Delays | ヒューマンライクな待機時間 |

## 🔧 Supported Actions / 対応アクション

| Action | Description |
|--------|-------------|
| `click_at` | 指定座標をクリック |
| `type_text_at` | テキスト入力 |
| `hover_at` | マウスホバー |
| `scroll_document` | ページスクロール |
| `scroll_at` | 指定位置でスクロール |
| `key_combination` | キーボードショートカット |
| `navigate` | URL遷移 |
| `go_back` / `go_forward` | 戻る/進む |
| `drag_and_drop` | ドラッグ&ドロップ |
| `wait_5_seconds` | 5秒待機 |

## 📁 Project Structure / プロジェクト構成

```
browseroperater/
├── src/
│   ├── __init__.py
│   ├── agent.py      # Main agent loop
│   ├── actions.py    # UI action handlers
│   ├── browser.py    # Browser management
│   ├── stealth.py    # Anti-detection
│   └── config.py     # Configuration
├── main.py           # CLI entry point
├── demo.py           # Demo script
├── requirements.txt  # Dependencies
├── setup.bat         # Windows setup
├── setup.sh          # Linux/Mac setup
└── README.md
```

## ⚠️ Important Notes / 注意事項

1. **API Key Security** - APIキーは環境変数で管理し、コードにハードコードしないでください
2. **Responsible Use** - ウェブサイトの利用規約を遵守してください
3. **Rate Limiting** - APIのレート制限に注意してください

## 🔑 Environment Variables / 環境変数

| Variable | Required | Description |
|----------|----------|-------------|
| `GOOGLE_API_KEY` | Yes | Gemini API Key |
| `BROWSER_HEADLESS` | No | Set `true` for headless mode |
| `STEALTH_MODE` | No | Set `false` to disable stealth |

## 📝 License

MIT License

## 🙏 Acknowledgments

- [Google Gemini](https://ai.google.dev/) - Computer Use API
- [Playwright](https://playwright.dev/) - Browser automation
- [playwright-stealth](https://github.com/nickreese/playwright-stealth) - Stealth techniques