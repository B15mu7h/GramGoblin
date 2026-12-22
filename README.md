<img width="661" height="593" alt="Screenshot 2026-12-23 at 1 03 57 am" src="https://github.com/user-attachments/assets/c7fab7b3-abe6-47a6-9cc8-32f695b07e01" />


## GramGoblin 
WELCOME to the [ GOBLIN TEA SERVICE ] - Freshly scraped data, straight from the pot. 
Give it a Telegram bot token and chat ID, and it’ll happily spill all the API tea ☕✨

I recently came across some phishing infrastructure which was being used to exfiltrate victim data via Telegram...fortunately for me Telegram tokens and chat IDs were hardcoded into the phishing page DOM (🙊). As this was being used most likely as a phishing SaaS I had HUNDREDS of token/chatID combos to rifle through! 

To automate the process of finding out as much information as possible about these accounts I created GramGoblin. 

# How GramGoblin Works 

1. GramGoblin needs an input file that has all tokens/chatIDs they will need to be added to a targets.txt file in the following format:

/#Format: BOT_TOKEN,CHAT_ID

7184920351:AAH9xL2mP8vQ4wR7tY1nB6cZ3kF5jD0sE8g,-1001948273650

Add additional token/chatID combos on a. new line. 

2. chmod +x

3. python3 GramGoblin.py targets.txt

successful execution will look like this --> 

<img width="771" height="105" alt="Screenshot 2026-12-22 at 11 40 11 pm" src="https://github.com/user-attachments/assets/02627a7b-bff3-4233-a7b7-f29a8ce02f12" />


4. output file with information on all token/chatID will be added to the same directory.

tiny snippet of output -->  

<img width="225" height="167" alt="Screenshot 2026-12-22 at 11 42 49 pm" src="https://github.com/user-attachments/assets/e864b25c-0417-4963-9fc8-82c55e98427f" />

