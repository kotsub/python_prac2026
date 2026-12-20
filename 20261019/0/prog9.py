from collections import Counter

article = input().split()
note = input().split()
article_counts = Counter(article)
note_counts = Counter(note)
remaining = article_counts - note_counts

if remaining:
    print("Нельзя")
else:
    print("Можно")
