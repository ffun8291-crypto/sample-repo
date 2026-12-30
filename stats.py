from calc import average

def describe(scores):
    if average(scores) == 0:
        return "no scores"
    return "has scores"
