#!/usr/bin/env python
# coding: utf-8

# In[1]:


#Code by Andrey S. Ricahuerta, BS Chemical Engineering 1A


# In[2]:


# Mood Check-In Journal
"""This program is a daily mood check-in journal with a music twist.
It uses loops and iteration to collect the user's mood three times
a day — morning, afternoon, and night. Each session asks the user
to pick from a list of 13 moods. At the end, the program counts
how many times each mood appeared and identifies the most frequent
mood of the day."""


# In[7]:


# - Collects the user's name and greets them
# - Displays all valid moods so the user knows what to type

name = input("What is your name? ").strip().title()

print(f"\nHi {name}! You will be asked how you feel 3 times today.")
print("\nHere are the moods you can choose from:")
print("  ", ', '.join(valid_moods))


# In[8]:


# - Uses a for loop to go through 3 sessions (Morning, Afternoon, Night)
# - Inside each session, a while loop keeps asking until the user types a valid mood
# - break exits the while loop once a valid mood is received
# - A counter tracks how many times each mood was entered

logged_moods = []

mood_count = {}
for mood in valid_moods:
    mood_count[mood] = 0

print("\n--- Daily Mood Check-In ---")

for session in sessions:
    print(f"\n{session} check-in:")

    while True:
        user_mood = input(f"  How are you feeling this {session.lower()}? ").strip().lower()

        if user_mood in valid_moods:
            print(f"  Got it, you feel {user_mood}.")
            logged_moods.append(user_mood)
            mood_count[user_mood] = mood_count[user_mood] + 1
            break
        else:
            print(f"  '{user_mood}' is not on the list. Please try again.")

print("\nAll 3 check-ins done!")


# In[9]:


# - Displays the mood logged for each session
# - Uses filtering in a loop to show only moods that were actually entered
# - Uses the largest value idiom to find the most frequent mood
# - Uses a boolean variable to detect ties

print("\n--- Your Mood Summary ---")
print(f"Name: {name}")
print()

print("What you logged:")
for i in range(3):
    print(f"  {sessions[i]}: {logged_moods[i].capitalize()}")

print("\nMood count:")
found_any = False

for mood in valid_moods:
    if mood_count[mood] > 0:
        print(f"  {mood.capitalize()}: {mood_count[mood]} time(s)")
        found_any = True

if not found_any:
    print("  Nothing recorded.")

most_frequent_mood = None
highest_count = -1
is_tie = False

for mood in valid_moods:
    if mood_count[mood] > highest_count:
        highest_count = mood_count[mood]
        most_frequent_mood = mood
        is_tie = False
    elif mood_count[mood] == highest_count and mood_count[mood] > 0:
        is_tie = True

print("\nMost frequent mood:")
if is_tie:
    print(f"  It's a tie, {name} had different moods throughout the day.")
else:
    print(f"  {most_frequent_mood.capitalize()} appeared the most today.")

print("\nDone!")


# In[ ]:


## Reflection (Markdown)

### What I learned:
- I learned that a **for loop** is good when you already know how many times the loop will run. In this case it was 3 times for the 3 sessions.
- I also used a **while True loop with break** for the first time. I used it so the program keeps asking the user if they type a wrong mood.
- The *counter pattern* was useful here because I needed to count how many times each mood appeared. I did it by writing mood_count[mood] = mood_count[mood] + 1 inside the loop.
- I used the *largest value idiom* from the lesson to find the most frequent mood. I started highest_count at -1 and updated it every time a bigger count was found.
- I added a *boolean variable* is_tie to handle the case where two moods appear the same number of times. I thought this was a good edge case to cover.
- *Filtering in a loop* helped me only show moods that were actually entered by the user instead of printing all 13 every time.

### Connection to previous portfolios:
- I kept the same 13 moods from Portfolio 2 and 3 so the project still feels connected.
- In the previous portfolios the program only ran once. Here I used a loop so it runs 3 times which felt like a big upgrade.
- This one does not recommend a genre like before. Instead it focuses on tracking and summarizing the mood which fit the chapter topic better.

