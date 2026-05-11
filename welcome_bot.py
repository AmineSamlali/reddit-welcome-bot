import praw
import time
import json
import os
import logging

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s][%(asctime)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

WELCOMED_FILE = "welcomed_users.json"

def load_welcomed():
    if os.path.exists(WELCOMED_FILE):
        with open(WELCOMED_FILE, "r") as f:
            return json.load(f)
    return {}

def save_welcomed(data):
    with open(WELCOMED_FILE, "w") as f:
        json.dump(data, f)

def is_first_interaction(reddit, username, subreddit_name):
    count = 0
    for comment in reddit.subreddit(subreddit_name).comments(limit=100):
        if str(comment.author) == username:
            count += 1
        if count > 1:
            return False
    return True

def send_welcome(item, username, config):
    subreddit_name = str(item.subreddit)
    message = config["welcome_message"].format(
        username=username,
        subreddit=subreddit_name,
        rules_link=f"https://www.reddit.com/r/{subreddit_name}/about/rules"
    )
    try:
        item.reply(message)
        logger.info(f"Welcomed u/{username} in r/{subreddit_name}")
    except Exception as e:
        logger.error(f"Failed to welcome u/{username}: {e}")

def run_bot():
    with open("config.json", "r") as f:
        config = json.load(f)

    reddit = praw.Reddit(
        client_id=config["client_id"],
        client_secret=config["client_secret"],
        username=config["bot_name"],
        password=config["password"],
        user_agent="welcome-bot by u/" + config["bot_name"]
    )

    welcomed = load_welcomed()
    logger.info("Welcome bot started.")

    while True:
        try:
            for subreddit_name in config["subreddits"]:
                subreddit = reddit.subreddit(subreddit_name)

                if subreddit_name not in welcomed:
                    welcomed[subreddit_name] = []

                for submission in subreddit.new(limit=10):
                    username = str(submission.author)
                    if username == "None" or username == config["bot_name"]:
                        continue
                    if username not in welcomed[subreddit_name]:
                        if is_first_interaction(reddit, username, subreddit_name):
                            send_welcome(submission, username, config)
                            welcomed[subreddit_name].append(username)
                            save_welcomed(welcomed)

                for comment in subreddit.comments(limit=20):
                    username = str(comment.author)
                    if username == "None" or username == config["bot_name"]:
                        continue
                    if username not in welcomed[subreddit_name]:
                        if is_first_interaction(reddit, username, subreddit_name):
                            send_welcome(comment, username, config)
                            welcomed[subreddit_name].append(username)
                            save_welcomed(welcomed)

        except Exception as e:
            logger.error(f"Error: {e}")

        time.sleep(60)

if __name__ == "__main__":
    run_bot()
