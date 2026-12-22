<div align="center">
  <img width="240" alt="Gram Goblin Logo" src="https://github.com/user-attachments/assets/b4e50f82-908e-49c0-933b-5cdc31041c53" />
</div>


## Gram Goblin
WELCOME to the [ GOBLIN TEA SERVICE ]&trade; - Freshly scraped data, straight from the pot. 
Give it a Telegram bot token and chat ID, and it’ll happily spill all the API tea ☕✨

I recently came across phishing infrastructure which was being used to collect victim data via Telegram...fortunately for me bot tokens and chat IDs were hardcoded into the phishing page source (🙊). While inspecting exposed Telegram bot tokens in phishing kits is a well-known threat intel technique, manually triaging hundreds of affiliate BOT_TOKEN,CHAT_ID pairs from a PhaaS campaign quickly gets tedious. So I built Gram Goblin to automate the heavy lifting!

To put it simply - gram Goblin batch-processes lists of token/chat pairs to map out bot operators, connected channels, and phishing infrastructure overlap as well as rapidly separating live tokens from dead ones, grouping bots by shared admin IDs, and pivoting on linked infrastructure.

# How GramGoblin Works 

1. GramGoblin needs an input file (named ```targets.txt```) that has all tokens/chatIDs they will need to be added to a targets.txt file in the following format:

<img width="474" height="63" alt="Screenshot 2026-12-23 at 1 13 14 am" src="https://github.com/user-attachments/assets/2284b698-0eba-41ac-b3f0-c7df54337583" />

* Add additional token/chatID combos on a new line.

2. ```chmod +x```

3. ```python3 GramGoblin.py targets.txt```

$\color{#2ea043}{\textsf{successful execution will look like this as each combo is checked}}$ --> 

<img width="771" height="105" alt="Screenshot 2026-12-22 at 11 40 11 pm" src="https://github.com/user-attachments/assets/02627a7b-bff3-4233-a7b7-f29a8ce02f12" />


4. Output file (```hotTea.json```) will be added to the same directory.

Enjoy your tea!

<div align="center">
  <img width="120" alt="Hot Tea" src="https://github.com/user-attachments/assets/25339c72-e75c-43a1-94e1-faf246abec49" />
</div>




