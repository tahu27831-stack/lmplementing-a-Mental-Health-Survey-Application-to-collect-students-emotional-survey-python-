import tkinter as tk
from tkinter import ttk
import pandas as pd
import matplotlib.pyplot as plt

class MentalHealthSurveyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mental Health Survey Application")

        # Initialize variables to store survey responses
        self.survey_responses = {'q1': [], 'q2': [], 'q3': [], 'q4': [], 'q5': [],
                                 'q6': [], 'q7': [], 'q8': [], 'q9': [], 'q10': [],
                                 'q11': [], 'q12': [], 'q13': [], 'q14': [], 'q15': [],
                                 'q16': [], 'q17': [], 'age': [], 'sex': [], 'ethnicity': [],
                                 'hobby': [], 'sports': [], 'bmi': [], 'heartrate': []}

        # Create survey questions
        questions = ["Little interest or pleasure in doing things",
                     "Feeling down, depressed, or hopeless",
                     "Trouble falling or staying asleep, or sleeping too much",
                     "Feeling tired or having little energy",
                     "Poor appetite or overeating",
                     "Feeling bad about yourself - or that you are a failure or have let yourself or your family down",
                     "Trouble concentrating on things, such as reading the newspaper or watching television",
                     "Moving or speaking so slowly that other people could have noticed, or the opposite - being so fidgety or restless that you have been moving around a lot more than usual",
                     "Thoughts that you would be better off dead, or of hurting yourself",
                     "How difficult have these problems made it for you at work, home, or with other people?",
                     "How much have these problems interfered with your ability to work, take care of things at home, or get along with other people?",
                     "How much have these problems interfered with your ability to enjoy life, such as family, friends, hobbies, and other social activities?",
                     "How much have these problems interfered with your ability to concentrate, remember things, or make decisions?",
                     "How much have these problems interfered with your ability to move or speak, such as being slowed down or restless and fidgety?",
                     "How much have you been bothered by feeling down, depressed, or hopeless that you have stopped doing some of your usual activities?",
                     "How much have you been bothered by moving or speaking so slowly that other people could have noticed, or the opposite - being so fidgety or restless that you have been moving around a lot more than usual?",
                     "If you checked off any problems, how difficult have these problems made it for you at work, home, or with other people?"]

        # Create survey GUI
        self.create_survey_gui(questions)

    def create_survey_gui(self, questions):
        # Create labels and question options
        for i, question in enumerate(questions):
            ttk.Label(self.root, text=question).grid(row=i, column=0, sticky="w", padx=10, pady=5)
            ttk.Combobox(self.root, values=["Not at all", "Several days", "More than half the days", "Nearly every day"],
                         state="readonly", width=20, name=f"q{i + 1}").grid(row=i, column=1, padx=10, pady=5)

        # Create labels for demographic information
        ttk.Label(self.root, text="Age").grid(row=len(questions), column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(self.root, width=20, name="age").grid(row=len(questions), column=1, padx=10, pady=5)

        ttk.Label(self.root, text="Sex").grid(row=len(questions) + 1, column=0, sticky="w", padx=10, pady=5)
        ttk.Combobox(self.root, values=["Male", "Female", "Other"], state="readonly", width=20, name="sex").grid(row=len(questions) + 1, column=1, padx=10, pady=5)

        ttk.Label(self.root, text="Ethnicity").grid(row=len(questions) + 2, column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(self.root, width=20, name="ethnicity").grid(row=len(questions) + 2, column=1, padx=10, pady=5)

        ttk.Label(self.root, text="Hobby").grid(row=len(questions) + 3, column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(self.root, width=20, name="hobby").grid(row=len(questions) + 3, column=1, padx=10, pady=5)

        ttk.Label(self.root, text="Sports").grid(row=len(questions) + 4, column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(self.root, width=20, name="sports").grid(row=len(questions) + 4, column=1, padx=10, pady=5)

        ttk.Label(self.root, text="BMI").grid(row=len(questions) + 5, column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(self.root, width=20, name="bmi").grid(row=len(questions) + 5, column=1, padx=10, pady=5)

        ttk.Label(self.root, text="Heart Rate").grid(row=len(questions) + 6, column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(self.root, width=20, name="heartrate").grid(row=len(questions) + 6, column=1, padx=10, pady=5)

        # Create submit button
        ttk.Button(self.root, text="Submit", command=self.submit_survey).grid(row=len(questions) + 7, column=0, columnspan=2, pady=10)

    def submit_survey(self):
        # Retrieve and store survey responses
        for i in range(1, 18):
            question_response = self.root.nametowidget(f"q{i}").get()
            self.survey_responses[f'q{i}'].append(question_response)

        # Retrieve and store demographic information
        self.survey_responses['age'].append(self.root.nametowidget("age").get())
        self.survey_responses['sex'].append(self.root.nametowidget("sex").get())
        self.survey_responses['ethnicity'].append(self.root.nametowidget("ethnicity").get())
        self.survey_responses['hobby'].append(self.root.nametowidget("hobby").get())
        self.survey_responses['sports'].append(self.root.nametowidget("sports").get())
        self.survey_responses['bmi'].append(self.root.nametowidget("bmi").get())
        self.survey_responses['heartrate'].append(self.root.nametowidget("heartrate").get())

        # Clear survey input fields
        for i in range(1, 18):
            self.root.nametowidget(f"q{i}").set("")
        self.root.nametowidget("age").delete(0, tk.END)
        self.root.nametowidget("sex").set("")
        self.root.nametowidget("ethnicity").delete(0, tk.END)
        self.root.nametowidget("hobby").delete(0, tk.END)
        self.root.nametowidget("sports").delete(0, tk.END)
        self.root.nametowidget("bmi").delete(0, tk.END)
        self.root.nametowidget("heartrate").delete(0, tk.END)

        # Save survey responses to CSV file
        self.save_survey_to_csv()

    def save_survey_to_csv(self):
        df = pd.DataFrame(self.survey_responses)
        df.to_csv("Result.csv", index=False)
        print("Survey results saved to Result.csv")

        # Generate statistics and visualization
        self.generate_statistics_and_visualization(df)

    def generate_statistics_and_visualization(self, df):
        # Generate statistics
        statistics = df.describe(include='all')

        # Visualize results
        plt.figure(figsize=(10, 5))

        # Example: Pie chart for answers to question 1
        plt.subplot(1, 2, 1)
        question1_counts = df['q1'].value_counts()
        plt.pie(question1_counts, labels=question1_counts.index, autopct='%1.1f%%', startangle=140)
        plt.title('Question 1 Distribution')

        # Example: Bar chart for age distribution
        plt.subplot(1, 2, 2)
        df['age'] = pd.to_numeric(df['age'], errors='coerce')
        df['age'].plot(kind='hist', bins=10, edgecolor='black')
        plt.title('Age Distribution')

        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    root = tk.Tk()
    app = MentalHealthSurveyApp(root)
    root.mainloop()
