"""
Spam Shield - NLP Activity 1 (full solution)
Grades 8-12 | 30 minutes | Python 3, standard library only

Real world: Gmail, Outlook, and SMS give every message a score
and move risky ones to the spam folder. We use a simple version.
"""
# --------------------------------------------------------------
# Step 1: Spam words and how "spammy" each one is (its weight)
# --------------------------------------------------------------
SPAM_WORDS = {
    "free": 2, "winner": 3, "won": 3, "prize": 3, "lottery": 3,
    "urgent": 2, "click": 2, "claim": 2, "cash": 2, "verify": 2,
    "congratulation": 2, "offer": 1, "limited": 1, "now": 1, "account": 1,
}

THRESHOLD = 4        # a score at or above this means SPAM
USE_LEET = False     # "Break it" step: set to True to catch WINNER, click, prize

LEET = str.maketrans("1345@$", "ieasoas")  # 1->i, 3->e, 4->a, 5->s, @->a, $->s
PUNCTUATION = ".,!?:;\"'()"



# -------------------------------------------------------------
# Step 2: Clean one word, then split a message into clean words
# -------------------------------------------------------------
def clean_word(word):
    word = word.lower()  
    if USE_LEET:
        word = word.translate(LEET)
    return word.strip(PUNCTUATION)


def tokensize(message):
    words = []
    for word in message.split():
        clean = clean_word(word)
        if clean:
            words.append(clean)
    return words


# -----------------------------------------------------------------
# Step 3: Add up the weights of every spam word in the meassage
# -----------------------------------------------------------------
def score_message(message):
    score = 0
    for word in tokensize(message):
        score += SPAM_WORDS.get(word, 0)
    return score


# -----------------------------------------------------------------
# Step 4: Decide SPAM or SAFE, and explain which words were flagged
# -----------------------------------------------------------------
def classify(messsage):
    if spam_score(messsage) >= THRESHOLD:
        return "SPAM"