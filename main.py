# Function to calculate grade
def get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"


students = []

# Read student data from file
with open("students.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")

        name = data[0]
        marks = list(map(int, data[1:]))

        total = sum(marks)
        average = total / len(marks)
        grade = get_grade(average)

        students.append({
            "name": name,
            "marks": marks,
            "total": total,
            "average": average,
            "grade": grade
        })

# Find topper
topper = max(students, key=lambda x: x["total"])

# Display results
print("\n========== STUDENT RESULT ANALYZER ==========\n")

for s in students:
    print(f"Name     : {s['name']}")
    print(f"Marks    : {s['marks']}")
    print(f"Total    : {s['total']}")
    print(f"Average  : {s['average']:.2f}")
    print(f"Grade    : {s['grade']}")
    print("--------------------------------------------")

# Display topper
print(f"\n🏆 Topper: {topper['name']} with {topper['total']} marks")

# Save results to file
with open("result.txt", "w") as f:
    f.write("STUDENT RESULTS\n\n")

    for s in students:
        f.write(f"Name: {s['name']}\n")
        f.write(f"Marks: {s['marks']}\n")
        f.write(f"Total: {s['total']}\n")
        f.write(f"Average: {s['average']:.2f}\n")
        f.write(f"Grade: {s['grade']}\n")
        f.write("-----------------------------\n")

    f.write(f"\nTopper: {topper['name']} with {topper['total']} marks")


# 📊 GRAPH PART
import matplotlib.pyplot as plt

names = [s["name"] for s in students]
totals = [s["total"] for s in students]

plt.bar(names, totals)

# Show values on bars
for i, value in enumerate(totals):
    plt.text(i, value, str(value), ha='center')

plt.title("Student Performance Analysis")
plt.xlabel("Students")
plt.ylabel("Total Marks")

plt.grid(axis='y')
plt.show()