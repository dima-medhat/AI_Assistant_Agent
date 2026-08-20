from langchain.tools import tool
import datetime


@tool
def get_current_time() -> str:
    """
    Get the current time and date.
    
    Use this tool when the user asks about:
    - "What time is it?"
    - "What day is today?"
    - "Current date"
    - "What is the date today?"
    - "Tell me the time"
    - "Today's date"
    - "What day of the week is it?"
    - "Current time"
    - Any question about the present time, date, or day
    
    This tool does NOT need any input parameters.
    It reads the system clock and returns the current information.
    
    Returns:
        str: The current time and date in a human-readable format.
    """
    
    now = datetime.datetime.now()
    
    time_str = now.strftime('%I:%M %p')      # Example: 10:30 PM
    date_str = now.strftime('%A, %B %d, %Y')  # Example: Friday, August 14, 2026
    
    return f"⏰ Current time: {time_str}\n📅 Current date: {date_str}"