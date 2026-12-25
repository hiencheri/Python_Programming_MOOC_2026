class BallPlayer:
    def __init__(self, name: str, number: int, goals: int, passes: int, minutes: int):
        self.name = name
        self.number = number
        self.goals = goals
        self.passes = passes
        self.minutes = minutes

    def __str__(self):
        return (f'BallPlayer(name={self.name}, number={self.number}, '
            f'goals={self.goals}, passes={self.passes}, minutes={self.minutes})')
    


# Write your solution here
def most_goals(list_players: list):
    new_list= sorted(list_players, key= lambda player: player.goals)
    return new_list[-1].name
def most_points(list_players: list):
    new_list=sorted(list_players, key=lambda player: (player.goals+ player.passes))
    return (new_list[-1].name, new_list[-1].number)
def least_minutes(list_players: list):
    return min(list_players, key=lambda player: player.minutes)
if __name__ =="__main__":
   
    player1 = BallPlayer("Archie Bonkers", 13, 5, 12, 46)
    player2 = BallPlayer("Speedy Tickets", 7, 2, 26, 55)
    player3 = BallPlayer("Cruella De Hill", 9, 1, 32, 26)
    player4 = BallPlayer("Devilled Tasmanian", 12, 1, 11, 41)
    player5 = BallPlayer("Donald Quack", 4, 3, 9, 12)
    
    team = [player1, player2, player3, player4, player5]
    print(most_goals(team))
    print(most_points(team))
    print(least_minutes(team))