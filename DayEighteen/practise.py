from datetime import datetime

# Function to calculate average using *args
def average_score(*scores):
    return sum(scores) / len(scores)

# Input student names and scores
students = ["Neha", "Roshni", "Shruti", "Santosh"]
scores = [85, 90, 78, 92]

results = [f"{students[i]} scored {scores[i]}" for i in range(len(students))]
# Use lambda to sort by name
sorted_results = sorted(results, key=lambda x: x.lower())

# Save results to file with current date and time
with open("student_scores.txt", "a") as file:
    file.write(f"\n--- {datetime.now()} ---\n")
    for r in sorted_results:
        file.write(r + "\n")

print("All student scores saved successfully!")
print("Average Score:", average_score(*scores))
