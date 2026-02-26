import csv
import os
from django.conf import settings
from .models import Student

def run_etl():
    try:
        file_path = os.path.join(settings.BASE_DIR, 'students.csv')

        with open(file_path, newline='') as file:
            reader = csv.DictReader(file)

            for row in reader:
                name = row['name']
                score = int(row['score'])

                # TRANSFORM
                passed = True if score >= 50 else False

                # LOAD
                student, created = Student.objects.update_or_create(
                    name=name,
                    defaults={
                        'score': score,
                        'passed': passed
                    }
                )

                if created:
                    print(f"Inserted: {name}")
                else:
                    print(f"Updated: {name}")

        print("ETL process completed successfully!")

    except FileNotFoundError:
        print("Error: students.csv file not found.")
    except Exception as e:
        print(f"Unexpected error: {e}")