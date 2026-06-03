
# Study Time Tracker
study_hours = []
print("Enter study hours for 7 days:")
for day in range(1, 8):
    hours = float(input(f"Day {day}: "))
    study_hours.append(hours)
# To Calculate total weekly hours
total_hours = sum(study_hours)
# To Calculate average daily hours
average_hours = total_hours / 7
# Display results
print("\n--- Study Time Report ---")
print("Daily Study Hours:", study_hours)
print("Total Weekly Hours:", total_hours)
print("Average Daily Hours:", round(average_hours, 2))