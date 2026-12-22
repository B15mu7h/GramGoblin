<div align="center">
  <img width="240" alt="Gram Goblin Logo" src="https://github.com/user-attachments/assets/b4e50f82-908e-49c0-933b-5cdc31041c53" />
</div>


## GramGoblin 
WELCOME to the [ GOBLIN TEA SERVICE ] - Freshly scraped data, straight from the pot. 
Give it a Telegram bot token and chat ID, and it’ll happily spill all the API tea ☕✨

I recently came across phishing infrastructure which was being used to collect victim data via Telegram...fortunately for me bot tokens and chat IDs were hardcoded into the phishing page DOM (🙊). As this was being used most likely as a phishing SaaS I had HUNDREDS of token/chatID combos to rifle through! 

To automate the process of finding out as much information as possible about these bots and accounts I created GramGoblin. 

# How GramGoblin Works 

1. GramGoblin needs an input file (named ```targets.txt```) that has all tokens/chatIDs they will need to be added to a targets.txt file in the following format:

<img width="474" height="63" alt="Screenshot 2026-12-23 at 1 13 14 am" src="https://github.com/user-attachments/assets/2284b698-0eba-41ac-b3f0-c7df54337583" />

* Add additional token/chatID combos on a new line.

2. ```chmod +x```

3. ```python3 GramGoblin.py targets.txt```

successful execution will look like this --> 

<img width="771" height="105" alt="Screenshot 2026-12-22 at 11 40 11 pm" src="https://github.com/user-attachments/assets/02627a7b-bff3-4233-a7b7-f29a8ce02f12" />


4. Output file (hotTea.json) will be added to the same directory.

tiny snippet of output -->  

<img width="225" height="167" alt="Screenshot 2026-12-22 at 11 42 49 pm" src="https://github.com/user-attachments/assets/e864b25c-0417-4963-9fc8-82c55e98427f" />

Enjoy your tea!

<img width="255" height="170" alt="Screenshot 2026-12-23 at 1 18 15 am" src="https://github.com/user-attachments/assets/a0e04f67-4309-4110-96a9-eddb4e15f811" />


