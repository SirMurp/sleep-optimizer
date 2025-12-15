from datetime import datetime, timedelta

def suggest_wake_up_times(bedtime_str, fall_asleep_time=14):
    try:
        bedtime = datetime.strptime(bedtime_str, "%H:%M")
    except ValueError:
        return "Invalid time format. Please use HH:MM in 24-hour format."
    
    bedtime += timedelta(minutes=fall_asleep_time)
    sleep_cycle = 90
    optimal_wake_times = []
    for cycles in range(4, 7):
        wake_time = bedtime + timedelta(minutes=cycles * sleep_cycle)
        optimal_wake_times.append(wake_time.strftime("%I:%M %p"))
    
    return optimal_wake_times

def suggest_bedtimes(desired_wake_str, fall_asleep_time=14):
    try:
        wake_time = datetime.strptime(desired_wake_str, "%H:%M")
    except ValueError:
        return "Invalid time format. Please use HH:MM in 24-hour format."
    
    sleep_cycle = 90
    optimal_bedtimes = []
    for cycles in range(6, 3, -1):
        bedtime = wake_time - timedelta(minutes=cycles * sleep_cycle + fall_asleep_time)
        optimal_bedtimes.append(bedtime.strftime("%I:%M %p"))
    
    return optimal_bedtimes

print("=== Sleep Optimizer ===")
choice = input("Do you want to enter your bedtime or wake-up time? (bedtime/wake): ").lower()

if choice == "bedtime":
    bedtime_input = input("Enter your bedtime (HH:MM, 24-hour format): ")
    wake_times = suggest_wake_up_times(bedtime_input)
    print("\nOptimal wake-up times based on your sleep cycles:")
    for t in wake_times:
        print(f"- {t}")
    
elif choice == "wake":
    wake_input = input("Enter your desired wake-up time (HH:MM, 24-hour format): ")
    bedtimes = suggest_bedtimes(wake_input)
    print("\nRecommended bedtimes to wake up refreshed:")
    for t in bedtimes:
        print(f"- {t}")

else:
    print("Invalid choice. Please type 'bedtime' or 'wake'.")
