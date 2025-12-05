import mysql.connector
import pyttsx3
import time

# Initialize voice engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 150)

def speak(text):
    engine.say(text)
    engine.runAndWait()

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="medicine_db"
)

cur = conn.cursor()

def get_tablets_details(disease):
    query = """
    SELECT DISTINCT tablet, severity, timing, dosage, notes
    FROM new_medicine
    WHERE disease = %s
    """
    cur.execute(query, (disease.lower(),))
    return cur.fetchall()

print("Type 'exit' to quit the program.")

while True:
    disease = input("\nEnter disease name: ").strip()

    if disease.lower() == "exit":
        break

    tablets = get_tablets_details(disease)

    if tablets:
        # speaks disease + medicines
        tablet_names = [t[0] for t in tablets]
        names_text = f"For {disease}, suggested tablets are: " + ", ".join(tablet_names)

        print(names_text)
        speak(names_text)

        print("\nSuggested tablets with details:")
        for t in tablets:
            tab, severity, timing, dosage, notes = t
            full_info = (
                f"- {tab}. Severity {severity}. "
                f"Timing {timing}. Dosage {dosage}. Notes {notes}."
            )
            print(full_info)
        speak(full_info)
        time.sleep(0.5)

    else:
        print("No tablets found for this disease.")
        speak("No tablets found for this disease.")

cur.close()
conn.close()
