user_score = [20,17,16]
def Final_Percentage(user_score):
    o = 0
    t = 0
    n = 0
    for i in user_score:
        o += i
        n = n+1

    t = n*20
    per = round(((o/t)*100),2)
    print(f"{per}")

Final_Percentage(user_score)    