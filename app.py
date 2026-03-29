topic = input("Enter topic: ")

facts = [
    f"🔥 You won't believe this about {topic}",
    f"😳 Shocking fact about {topic}",
    f"🚀 Most people don't know this about {topic}"
]

print("\n--- Your Script ---\n")

for i, fact in enumerate(facts, 1):
    print(f"{i}. {fact}")

print("\nFollow for more 🔥")
