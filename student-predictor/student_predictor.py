import numpy as np

# 1. Sample Training Dataset
# Columns: [Study Hours/Week, Attendance %, Previous Exam Score]
X_train = np.array([
    [2.0,  60, 50],
    [4.0,  65, 55],
    [5.0,  70, 60],
    [6.5,  75, 65],
    [8.0,  80, 70],
    [10.0, 85, 78],
    [12.0, 90, 82],
    [14.0, 95, 88],
    [15.0, 98, 92],
    [3.0,  55, 45],
    [7.0,  78, 68],
    [11.0, 88, 80]
])

# Target Output: Final Exam Score
y_train = np.array([52, 58, 63, 68, 74, 81, 86, 91, 95, 48, 71, 84])


class StudentPerformanceModel:
    def __init__(self):
        self.weights = None

    def fit(self, X, y):
        """Train the model using the Normal Equation: w = (X^T X)^(-1) X^T y"""
        # Add a column of 1s for the bias (intercept) term
        ones = np.ones((X.shape[0], 1))
        X_b = np.hstack((ones, X))
        
        # Calculate optimal weights
        self.weights = np.linalg.pinv(X_b.T @ X_b) @ X_b.T @ y

    def predict(self, student_data):
        """Predict final score for a single student dictionary"""
        features = np.array([
            1.0,  # Bias term
            student_data["study_hours"],
            student_data["attendance"],
            student_data["previous_score"]
        ])
        raw_score = features @ self.weights
        # Keep score bounded between 0 and 100
        return round(float(np.clip(raw_score, 0, 100)), 2)


def get_grade(score):
    if score >= 85:
        return "A (Pass)"
    elif score >= 70:
        return "B (Pass)"
    elif score >= 60:
        return "C (Pass)"
    elif score >= 50:
        return "D (Pass)"
    else:
        return "F (Fail)"


# --- Main Execution ---
if __name__ == "__main__":
    # Initialize and train the model
    model = StudentPerformanceModel()
    model.fit(X_train, y_train)

    print("=== Student Performance Prediction System ===")
    
    # Store student records in a list of dictionaries
    students = []

    while True:
        name = input("\nEnter student name (or 'q' to finish): ").strip()
        if name.lower() == 'q':
            break

        try:
            hours = float(input("Study hours per week (0-40): "))
            attendance = float(input("Attendance percentage (0-100): "))
            prev_score = float(input("Previous exam score (0-100): "))

            student_record = {
                "name": name,
                "study_hours": hours,
                "attendance": attendance,
                "previous_score": prev_score
            }

            predicted_score = model.predict(student_record)
            student_record["predicted_score"] = predicted_score
            student_record["grade"] = get_grade(predicted_score)
            students.append(student_record)

            print(f"-> Predicted Final Score for {name}: {predicted_score}% | Grade: {student_record['grade']}")

        except ValueError:
            print("Invalid input! Please enter numeric values for hours, attendance, and score.")

    # Print summary report
    if students:
        print("\n--- Summary Report ---")
        for s in students:
            print(f"{s['name']}: {s['predicted_score']}% ({s['grade']})")