studied_minutes = int(input("Enter the minutes you've studied: "))

study_hours = studied_minutes // 60 
remaining_minutes = studied_minutes % 60 

print(f"The total study time: {study_hours} hours and {remaining_minutes} minutes.")
