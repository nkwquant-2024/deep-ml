import math

def birthday_problem(n: int, days: int = 365) -> float:
    """
    Calculate the probability that at least two people share the same birthday.
    
    Args:
        n: Number of people in the group
        days: Number of days in a year (default 365)
    
    Returns:
        float: Probability of at least one shared birthday, rounded to 4 decimal places
    """
    # Your code here
    if n <= 1:
        P_nomatch = 1
    elif n > days:
        P_nomatch = 0
    else:
        P_nomatch = math.factorial(days)/math.factorial(days-n)*(1/days)**n

    return round(1-P_nomatch, 4)