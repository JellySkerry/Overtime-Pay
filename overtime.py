#-----------------------------------------
#Define Constants

STANDARD_HOURS = 40.0
OVERTIME_MULTI = 1.5

#-------------------------------------------
#Print Header
print(f"{'Name':<12} {'Reg Hrs':<12} {'OT Hrs':<12} {'Reg Pay':<12} {'OT Pay':<12} {'Total Pay':<12}")
print("-" * 75)

#-------------------------------------------
#Reading text file
try:
    with open("timesheet.txt", "r") as file:
        for line_num, line in enumerate(file, 1):
            line = line.strip()

            if not line:
                continue

            try:
                # Ensure this matches the order in timesheet.txt!
                # If file is: Name, Hours, Rate -> keep (name, hours, rate)
                # If file is: Name, Rate, Hours -> change to (name, rate, hours)
                name_str, hours_str, rate_str = line.split(",")
                name = name_str.strip()
                hours_worked = float(hours_str.strip())
                hourly_rate = float(rate_str.strip())

                # Calculate Regular & Overtime
                if hours_worked > STANDARD_HOURS:
                    regular_hours = STANDARD_HOURS
                    overtime_hours = hours_worked - STANDARD_HOURS
                else:
                    regular_hours = hours_worked
                    overtime_hours = 0.0

                regular_pay = regular_hours * hourly_rate
                overtime_pay = overtime_hours * (hourly_rate * OVERTIME_MULTI)
                total_pay = regular_pay + overtime_pay

                # Display formatted output
                print(
                    f"{name:<12} {regular_hours:<12.2f} {overtime_hours:<12.2f} "
                    f"${regular_pay:<11.2f} ${overtime_pay:<11.2f} ${total_pay:<11.2f}"
                )

            except ValueError:
                print(f"Skipping malformed data on line {line_num}: '{line}'")

except FileNotFoundError:
    print(
        "Error: The file 'timesheet.txt' was not found. Please place it in the same directory."
    )