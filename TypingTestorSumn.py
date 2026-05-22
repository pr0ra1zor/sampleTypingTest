import curses
import time
import random

words = [
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "I", "it", "for", "not", "on", "with", "he", "as", "you", 
    "do", "at", "this", "but", "his", "by", "from", "they", "we", "say", "her", "she", "or", "an", "will", "my", "one", 
    "all", "would", "there", "their", "what", "so", "up", "out", "if", "about", "who", "get", "which", "go", "me", "when",
    "make", "can", "like", "time", "no", "just", "him", "know", "take", "people", "into", "year", "your", "good", "some",
    "could", "them", "see", "other", "than", "then", "now", "look", "only", "come", "its", "over", "think", "also", "back",
    "after", "use", "two", "how", "our", "work", "first", "well", "way", "even", "new", "want", "because", "any", "these",
    "give", "day", "most", "us", "python", "code", "data", "learn", "study", "type", "fast", "slow", "quick", "lazy",
    "jump", "fix", "box", "quiz", "jazz", "wave", "flip", "done", "more", "time", "life", "free", "love", "hope", "help",
    "zone", "peak", "flow", "mind", "body", "soul", "peace", "calm", "rage", "fury", "happy", "sad", "joy", "pain", "wild",
    "tame", "dark", "light", "sun", "moon", "star", "sky", "earth", "fire", "water", "wind", "storm", "quiet", "loud",
    "soft", "hard", "warm", "cold", "big", "small", "tall", "short", "wide", "narrow", "deep", "shallow", "high", "low", "maybe", "guess",
    "chimera",  "coded", "code", "coding", "break", "chill", "stride", "conform",  "figure", "fix", "hop", "comrade", "friend", 
    "sound", "music", "tune",   
]

def generate_text(word_count=25):
    return " ".join(random.choices(words, k=word_count))

def calculate_wpm(start_time, end_time, typed_chars):
    time_in_minutes = (end_time - start_time) / 60
    words = typed_chars / 5
    return int(words / time_in_minutes)

def calculate_accuracy(target_text, typed_text):
    correct = sum(1 for t, u in zip(target_text, typed_text) if t == u)
    return int((correct / len(target_text)) * 100)

def main(stdscr):
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)  # Changed to yellow/orange
    curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)

    while True:
        stdscr.clear()
        choice = ""
        stdscr.addstr(0, 0, "Select mode: (1) Sample texts (2) Random words")
        stdscr.refresh()
        
        while choice not in ['1', '2']:
            choice = chr(stdscr.getch())
        
        target_text = ""
        if choice == '1':
            sample_texts = [
                "The quick brown fox jumps over the lazy dog.",
                "Pack my box with five dozen liquor jugs.",
                "How vexingly quick daft zebras jump!",
                "Two driven jocks help fax my big quiz.",
            ]
            target_text = random.choice(sample_texts)
        else:
            target_text = generate_text()
            
        typed_text = []
        current_pos = 0
        
        stdscr.clear()
        stdscr.addstr(0, 0, "Type the text below (ESC to exit):")
        stdscr.addstr(2, 0, target_text, curses.color_pair(3))
        stdscr.refresh()
        
        start_time = time.time()
        
        while current_pos < len(target_text):
            char = stdscr.getch()
            
            if char == 27:
                return
                
            if char in (8, 127):
                if typed_text:
                    typed_text.pop()
                    current_pos -= 1
            elif 32 <= char <= 126:
                if current_pos < len(target_text):
                    typed_text.append(chr(char))
                    color = curses.color_pair(1) if chr(char) == target_text[current_pos] else curses.color_pair(2)
                    stdscr.addch(2, current_pos, chr(char), color)
                    current_pos += 1
            
            stdscr.refresh()
        
        end_time = time.time()
        wpm = calculate_wpm(start_time, end_time, len(typed_text))
        accuracy = calculate_accuracy(target_text, typed_text)
        
        stdscr.addstr(4, 0, f"WPM: {wpm}")
        stdscr.addstr(5, 0, f"Accuracy: {accuracy}%")
        stdscr.addstr(7, 0, "Press any key to try again or ESC to exit")
        stdscr.refresh()
        
        if stdscr.getch() == 27:
            break

if __name__ == "__main__":
    curses.wrapper(main)