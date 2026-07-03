# 🤖 Auto Forward & Content Saver Bot V2

An advanced Telegram content forwarding and saving bot that automates message transfer from source chats (channels, groups, or bots) to target chats. Even if the source chat has forwarding restrictions enabled, this bot can download and re-upload the files seamlessly.

Designed for convenience, it supports custom captions, inline button insertion, content filters, duplicate message detection/removal, and both Bot and Userbot configurations.

---

## 🌟 Key Features

*   **🔒 Restricted Content Saver**: Seamlessly saves and forwards media/files from restricted channels, groups, or bots (chats with restricted forwarding/saving).
*   **📡 Public & Private Chat Support**: Forward messages from public channels without admin rights. For private chats, use your personal Userbot (Pyrogram session string) as a member of the source chat.
*   **📂 Saved Messages Cloning**: Batch or live forward your own "Saved Messages" using a Userbot.
*   **⚙️ Interactive Settings Panel**: Configure all filters, buttons, caption templates, and connection variables via a rich `/settings` menu.
*   **💾 Duplicate Detection & Prevention**: Integrate MongoDB to skip duplicate media files permanently. Use the `/unequify` command to scan and delete duplicates in existing target channels.
*   **📝 Custom Caption & Fillings**: Personalize file captions on the fly with dynamic placeholders:
    *   `{filename}`: Name of the file.
    *   `{size}`: Formatted file size.
    *   `{caption}`: The default caption.
*   **⏹️ Custom Inline Buttons**: Easily append custom URL buttons to forwarded messages.
*   **🕵️‍♀️ Advanced Message Filtering**: Toggle specific content type forwards:
    *   Text messages, Documents, Videos, Photos, Audios, Voices, Animations, Stickers, and Polls.
*   **🧪 Extra Filters**:
    *   Set maximum or minimum file size limits.
    *   Filter forwards by specific keywords.
    *   Skip files based on specific file extensions (blocklist).
*   **⚡ High Performance**: Powered by **Pyrogram** and **Pyrofork** with support for multi-workers.
*   **🌐 Uptime Monitoring**: Serves a built-in web status page and self-pings to stay active on cloud providers.

---

## 🛠️ Bot Commands

### User Commands
*   `/start` - Initialize the bot and check its status.
*   `/forward` or `/fwd` - Launch the interactive forwarding wizard.
*   `/unequify` - Search and delete duplicate documents/messages in a target chat.
*   `/settings` - Open the visual configuration dashboard.
*   `/reset` - Reset your configurations and filters to default.
*   `/cancel` - Terminate any active process or input wizard.

### Owner/Admin Commands
*   `/restart` - Restart the bot process.
*   `/resetall` - Reset configuration settings of all registered users in the database.
*   `/broadcast` - Broadcast the replied message to all users who have started the bot.

---

## ⚙️ Configuration Variables

The bot requires the following environment variables (configured via your dashboard or in a `.env` file):

| Variable | Required | Description |
| :--- | :--- | :--- |
| `API_ID` | **Yes** | Your Telegram API ID from [my.telegram.org](https://my.telegram.org). |
| `API_HASH` | **Yes** | Your Telegram API Hash from [my.telegram.org](https://my.telegram.org). |
| `BOT_TOKEN` | **Yes** | Telegram Bot Token obtained from [@BotFather](https://t.me/BotFather). |
| `BOT_SESSION` | No | Name for your bot's session file (default: `bot`). |
| `DATABASE` | **Yes** | Your MongoDB Connection URI for storing settings and duplicate maps. |
| `DATABASE_NAME`| No | The MongoDB database name to use (default: `forward-bot`). |
| `BOT_OWNER_ID` | **Yes** | Space-separated list of User IDs allowed to perform administrative commands. |
| `PORT` | No | Web server port for status pinging (default: `8080`). |

---

## 🚀 Deployment Guide

### Option 1: VPS Deployment (Recommended)

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/hrithikuday/AutoForward-Bot-V1.git
    cd AutoForward-Bot-V1
    ```

2.  **Install Dependencies**:
    Make sure you have python 3.9+ and ffmpeg installed on your system.
    ```bash
    pip3 install -r requirements.txt
    ```

3.  **Setup Environment Variables**:
    Create a `.env` file in the root directory:
    ```env
    API_ID=123456
    API_HASH=your_api_hash
    BOT_TOKEN=your_bot_token
    DATABASE=mongodb+srv://...
    BOT_OWNER_ID=987654321
    ```

4.  **Run the Bot**:
    ```bash
    python3 main.py
    ```

---

### Option 2: Docker Deployment

You can containerize the bot with Docker:

1.  **Build the Image**:
    ```bash
    docker build -t auto-forward-bot .
    ```

2.  **Run the Container**:
    ```bash
    docker run -d --name auto-forward-bot --env-file .env auto-forward-bot
    ```

---

### Option 3: Deploy to Render

1.  Fork this repository on GitHub.
2.  Click the deploy button below or link it via Render's dashboard.
3.  Fill in the environment variables specified in the Render configuration template.

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

---

### Option 4: Deploy to Heroku

1.  Create a new app on the [Heroku Dashboard](https://dashboard.heroku.com).
2.  Connect your GitHub repository and trigger the deploy.
3.  Configure your environment variables under App Settings > Config Vars.
4.  Configure the dyno command `python main.py`.

---

## 📜 Terms of Use
By using or modifying this bot, you agree to respect its original creators and abide by the terms of use guidelines. Refer to the [TERMS OF USE](https://github.com/devgaganin/Save-Restricted-Content-Bot-Repo/blob/main/TERMS_OF_USE.md) file.

## 🤝 Contributing
Contributions are welcome! Please open an issue or submit a pull request if you want to improve any filters, commands, or documentation.

## 📄 License
This project is licensed under the [MIT License](LICENSE).

---

### 👥 Dev & Support Group
*   **Owner**: XeonModz
*   **Updates Channel**: [devgagan](https://t.me/dev_gagan)
*   **Website**: [devgagan.in](https://devgagan.in)
