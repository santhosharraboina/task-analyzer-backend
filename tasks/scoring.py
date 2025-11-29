from datetime import date

def calculate_priority(task):
    
    score = 0


    days_left = (task["due_date"] - date.today()).days
    if days_left < 0:
        score += 40   
    else:
        score += max(0, 20 - days_left)  

   
    score += int(task.get("importance", 1)) * 5


    eps = task.get("estimated_hours", 0)
    if eps > 0:
        score += max(0, 10 - eps)  

    
    dep_count = len(task.get("dependencies", []))
    score += dep_count * 5

    return round(score, 2)
