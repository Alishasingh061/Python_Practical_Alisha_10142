# Name: Alisha
# Roll Number: 10142
# Unit: 1
# Question Number: 1.3 - Immutable Student Gradebook Analytics

def grade_for(pct):
    if pct >= 90:
        return "A"
    elif pct >= 75:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


n = int(input("Number of students: "))
records = []
for i in range(n):
    print(f"\nStudent {i + 1}")
    roll_no = int(input("  Roll no: "))
    name = input("  Name: ").strip()
    marks = tuple(float(input(f"  Marks in subject {j + 1} (out of 100): ")) for j in range(4))
    records.append((roll_no, name, marks))

students = tuple(records)  # nested tuple of tuples: (roll_no, name, (m1..m4))

# Compute results using tuple unpacking
results = []
for roll_no, name, (m1, m2, m3, m4) in students:
    total = m1 + m2 + m3 + m4
    pct = total / 4
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results.append((roll_no, name, total, pct, grade_for(pct), passed_all))
results = tuple(results)

print("\n" + "=" * 68)
print(f"{'Roll':<6}{'Name':<18}{'Total':>8}{'Percent':>10}{'Grade':>8}{'All Pass':>10}")
print("=" * 68)
for roll_no, name, total, pct, grade, passed in results:
    print(f"{roll_no:<6}{name:<18}{total:>8.1f}{pct:>9.2f}%{grade:>8}{'Yes' if passed else 'No':>10}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass topper  : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

subject_cols = tuple(zip(*(s[2] for s in students)))
print("\nSubject-wise averages:")
for idx, col in enumerate(subject_cols, start=1):
    print(f"  Subject {idx}: {sum(col) / len(col):.2f}")

print(f"\nStudents passing all subjects: {sum(r[5] for r in results)}")

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("\nRanked list (highest to lowest):")
for rank, name in enumerate(ranked, start=1):
    print(f"  {rank}. {name}")
print("Ranked tuple:", ranked)
