# Reddit Welcome Bot

A moderation tool that automatically welcomes new members to subreddit communities.

## Features
- Detects first-time posters and commenters in your subreddit
- Sends a personalized welcome message with community rules link
- Tracks welcomed users to avoid duplicate messages
- Runs continuously in the background

## Setup

1. Install dependencies:
```
pip install -r requirements.txt
```

2. Fill in `config.json` with your Reddit API credentials and target subreddits

3. Run the bot:
```
python welcome_bot.py
```

## Configuration

| Field | Description |
|---|---|
| `bot_name` | Your Reddit bot account username |
| `password` | Your Reddit bot account password |
| `client_id` | Reddit app client ID |
| `client_secret` | Reddit app client secret |
| `subreddits` | List of subreddits to monitor |
| `welcome_message` | Welcome message template |
