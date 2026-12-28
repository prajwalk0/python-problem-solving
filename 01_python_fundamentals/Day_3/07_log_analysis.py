# Problem 07: Server Log Analysis

logs = [
    "INFO", "ERROR", "WARNING", "INFO",
    "DEBUG", "ERROR", "INFO", "WARNING",
    "ERROR", "INFO", "DEBUG", "ERROR",
    "CRITICAL", "INFO", "WARNING", "ERROR",
    "INFO", "DEBUG", "INFO", "CRITICAL"
]

# 1. Count the total number of logs.
print("Total no. of logs", len(logs))
# 2. Create a dictionary containing the frequency of each log level.
frequency_dict ={}
for log in logs:
    if log in frequency_dict:
        frequency_dict[log] +=1
    else:
        frequency_dict[log] = 1
print(frequency_dict)
# 3. Find the number of unique log levels.
print("The number of unique log levels:", len(frequency_dict))
# 4. Find the most frequently occurring log level and its frequency.

# 5. Find the least frequently occurring log level and its frequency.

# 8. Find both minimum and maximum occuring word in single loop
highest_frequency = 0
lowest_frequency = float("inf")
most_frequent_log= ""
least_frequent_log = ""
for log, frequency in frequency_dict.items():
    if frequency > highest_frequency:
        highest_frequency = frequency
        most_frequent_log = log
    if frequency < lowest_frequency:
        lowest_frequency = frequency
        least_frequent_log = log
print(f"The highest frequency word is {most_frequent_log}", highest_frequency)
print(f"The lowest frequency word is {least_frequent_log}", lowest_frequency)

# 6. Extract all log levels that occur at least three times into a list.
frequent_logs = [
    log
    for log, frequency in frequency_dict.items()
    if frequency >= 3
]
print("All log levels occuring at least three times are:", frequent_logs)
# 7. Create a dictionary containing the percentage of each log level relative to the total number of logs, rounded to two decimal places.
log_percentage = {
    log : round((frequency/len(logs))*100, 2)
    for log, frequency in frequency_dict.items() 
}
print("Dictionary of log level mapped to its percentage:", log_percentage)

