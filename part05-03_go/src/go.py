# Write your solution here
def who_won(game_board: list):
    sum1=0
    sum2=0
    wonner=0
    for row in game_board:
        for square in row:
            if square==1:
                sum1+=1
            elif square==2:
                sum2+=1
    if sum1>sum2:
        wonner=1
    elif sum1<sum2:
        wonner=2
    else:
        wonner=0
    return wonner
if __name__=="__main__":
    game_board=[[1, 2, 1], [0, 0, 1], [1, 2, 0]]
    print(who_won(game_board))
