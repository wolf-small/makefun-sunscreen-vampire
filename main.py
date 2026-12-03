import os

PITCH = "Your fangs shouldn't have to wait for dark — SPF 100 sunscreen puts the lunch crowd back on the menu."
assert 1 <= len(PITCH) <= 199 and PITCH.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PITCH)
