#NAME: MOHIT MISHRA
#ENROLLMENT NO.0157CY231068
#BATCH: 5
#BATCH TIME: 10:30 AM


import random, datetime
from questions import python_q, dsa_q, dbms_q

students = []
logged_in = None
scores = []

# main program
def register():
    s = {}
    s["enrollment"] = input("Enrollment: ")
    s["name"] = input("Name: ")
    s["email"] = input("Email: ")
    s["branch"] = input("Branch: ")
    s["year"] = input("Year: ")
    s["contact"] = input("Contact: ")
    s["password"] = input("Password: ")
    students.append(s)
    print("Registration successful.\n")

def login():
    global logged_in
    email = input("Email: ")
    pwd = input("Password: ")
    for s in students:
        if s["email"] == email and s["password"] == pwd:
            logged_in = s
            print(f"Welcome {s['name']}!\n")
            return True
    print("Invalid login.\n")
    return False

def update_profile():
    if not logged_in:
        print("Login first.\n")
        return
    for k in ["name", "email", "branch", "year", "contact"]:
        val = input(f"Update {k} (leave blank to skip): ")
        if val.strip():
            logged_in[k] = val
    print("Profile updated.\n")

def show_profile():
    if not logged_in:
        print("Login first.\n")
        return
    print("\n--- Profile ---")
    for k, v in logged_in.items():
        if k != "password":
            print(f"{k.capitalize()}: {v}")
    print()

def take_quiz():
    if not logged_in:
        print("Login first.\n")
        return

    print("\nSelect Category:")
    print("1. DSA\n2. DBMS\n3. PYTHON")
    ch = input("Enter choice: ")

    if ch == "1":
        data = dsa_q.questions
        category = "DSA"
    elif ch == "2":
        data = dbms_q.questions
        category = "DBMS"
    elif ch == "3":
        data = python_q.questions
        category = "PYTHON"
    else:
        print("Invalid category.\n")
        return

    random.shuffle(data)
    quiz = data[:5]
    score = 0
    letters = ["A", "B", "C", "D"]

    for q in quiz:
        print("\n" + q["question"])
        for i, opt in enumerate(q["options"]):
            print(f"{letters[i]}. {opt}")
        ans = input("Answer (A/B/C/D): ").strip().upper()
        if ans in letters:
            if q["options"][letters.index(ans)].strip().lower() == q["answer"].strip().lower():
                print("Correct!\n")
                score += 1
            else:
                print(f"Wrong! Correct: {q['answer']}\n")
        else:
            print("Invalid input.\n")

    total = len(quiz)
    print(f"Score: {score}/{total}\n")
    scores.append({
        "enrollment": logged_in["enrollment"],
        "category": category,
        "marks": f"{score}/{total}",
        "datetime": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

def show_scores():
    if not scores:
        print("No scores yet.\n")
        return
    print("\nEnrollment\tCategory\tScore\t\tDateTime")
    for s in scores:
        print(f"{s['enrollment']}\t{s['category']}\t\t{s['marks']}\t{s['datetime']}")
    print()

def logout():
    global logged_in
    logged_in = None
    print("Logged out.\n")

while True:
    print("1. Register")
    print("2. Login")
    print("3. Quiz Menu")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        if not logged_in:
            print("Login first.\n")
            continue
        while True:
            print("\n--- Quiz Menu ---")
            print("1. Attempt Quiz")
            print("2. Score")
            print("3. Update Profile")
            print("4. Profile")
            print("5. Logout")
            print("6. Back to Main")
            ch2 = input("Enter choice: ")
            if ch2 == "1":
                take_quiz()
            elif ch2 == "2":
                show_scores()
            elif ch2 == "3":
                update_profile()
            elif ch2 == "4":
                show_profile()
            elif ch2 == "5":
                logout()
                break
            elif ch2 == "6":
                break
            else:
                print("Invalid choice.\n")
    elif choice == "4":
        break
    else:
        print("Invalid choice.\n")
