
      ,      ,
     /(.-""-.)\
 |\  \/      \/  /|       ( (  
 | \ / =.  .= \ / |        ) )    [ GOBLIN TEA SERVICE ]
 \( \   o\/o   / )/      .---.   -----------------------------------------------
  \_, '-/  \-' ,_/      (_____)~*  Freshly scraped data, straight from the pot.
    /   \__/   \         \   /  ~*
    \ \__/\__/ /          `-'
  ___\ \|--|/ /___
/`    \      /    `\



# GramGoblin
Give it a Telegram bot token and chat ID, and it’ll happily spill all the API tea ☕✨

I recently came across some phishing infrastructure which was being used to exfiltrate victim data via Telegram...unfortunately Telegram tokens and chat IDs were hardcoded into the phishing page DOM (🙊). As this was being used most likely as a phishing Saas I had HUNDREDS of token/chatID combos to rifle through! 

To automate the process of finding out as much information as possible about these accounts I created GramGoblin. 

## How GramGoblin Works ##

1. GramGoblin needs an input file that has all tokens/chatIDs they will need to be added to a targets.txt file in the following format:

# Format: BOT_TOKEN,CHAT_ID
7184920351:AAH9xL2mP8vQ4wR7tY1nB6cZ3kF5jD0sE8g,-1001948273650

Add additional token/chatID combos on a. new line. 

2. chmod +x

3. python3 GramGoblin.py targets.txt

4. output file with information on all token/chatID will be added to the same directory. 
