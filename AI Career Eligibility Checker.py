def get_skill_rating(prompt: str) -> int:
    while True:
        value = input(prompt).strip()
        if not value:
            print("Please enter a number between 1 and 10.")
            continue

        if not value.isdigit():
            print("Invalid input. Use only numbers 1 through 10.")
            continue

        rating = int(value)
        if 1 <= rating <= 10:
            return rating

        print("Rating must be between 1 and 10.")


print("=" * 40)
print("   AI CAREER ELIGIBILITY CHECKER")
print("=" * 40)

# Get user input
python_skill = get_skill_rating("Enter your Python skill rating (1-10): ")
sql_skill = get_skill_rating("Enter your SQL skill rating (1-10): ")
ml_skill = get_skill_rating("Enter your ML skill rating (1-10): ")

# Calculate average
average = (python_skill + sql_skill + ml_skill) / 3

# Determine eligibility level
print("\n" + "-" * 40)
if average < 4:
    print("🌱 Level: BEGINNER")
    print("Keep learning! Focus on building strong foundations.")
elif 4 <= average < 7:
    print("📚 Level: INTERMEDIATE")
    print("Great progress! Work on real-world projects to level up.")
else:
    print("🎯 Level: INTERNSHIP READY")
    print("Awesome! You're prepared to apply for AI internships.")
print("-" * 40)
