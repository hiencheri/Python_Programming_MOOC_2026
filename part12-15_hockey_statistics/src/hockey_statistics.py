# Write your solution here
import json
class Player:
    def __init__(self, name:str, nationality:str, assists:int, goals: int, penalties:int, team: str):
        self.name==name
        self.country=nationality
        self.assists=assists
        self.point= assists+ goals
        self.goals=goals
        self.penalties=penalties
        self.team=team
    def print_player(self):
        print(f"{self.name:20} {self.team} {self.goals:3} + {self.assists:2} = {self.point:3}")

class Players:
    def __init__(self):
        self.players=[]
    def add_file(self):
        file_name=input("file name: ")
        with open(file_name) as file:
            data=file.read()
            self.players=json.loads(data)
        print(f"read the data of {len(self.players)} players")
    def all_teams(self):        
        return sorted(list(set([player["team"] for player in self.players])))
    def all_countries(self):        
        return sorted(list(set([player["nationality"] for player in self.players])))
    def print_player(self, player):
        if player in self.players:
            print(f"{player["name"]:20} {player["team"]} {player["goals"]:3} + {player["assists"]:2} = {(player["goals"]+player["assists"]):3}")
    def players_team(self):
        team=input("team: ")
        list_players= [player for player in self.players if player["team"]==team]
        sort_players=sorted(list_players, key=lambda player : player["assists"]+player["goals"], reverse=True)
        for player in sort_players:
            self.print_player(player)
    def player_country(self):
        country=input("country: ")
        list_players= [player for player in self.players if player["nationality"]==country]
        sorted_players=sorted(list_players, key=lambda player:player["assists"]+player["goals"], reverse=True) 
        for player in sorted_players:
            self.print_player(player)
    def players_most_point(self):
        n=int(input("how many: "))
        list_player=sorted(self.players, key=lambda player: (player["assists"]+player["goals"],player["goals"]), reverse=True)
        for i in range(n):
            self.print_player(list_player[i])
    def players_most_goals(self):
        n=int(input("how many: "))
        list_player=sorted(self.players, key=lambda player: (player["goals"], -player["games"]), reverse=True)
        for i in range(n):
            self.print_player(list_player[i])



class Aplication:
    def __init__(self):
        self.app = Players()

    def help(self):
        input_string="""
commands:
0 quit
1 search for player
2 teams
3 countries
4 players in team
5 players from country
6 most points
7 most goals"""
        print(input_string)
    def read_file(self):
       
        self.app.add_file()
        self.help()
    def search_player(self):
        player_name=input("name: ")
        for player in self.app.players:
            if player_name == player["name"]:
                print(f"{player["name"]:20} {player["team"]} {player["goals"]:3} + {player["assists"]:2} = {(player["goals"]+player["assists"]):3}")
    def teams(self):
        list_team = self.app.all_teams()
        for team in list_team:
            print(team)
    def countries(self):
        list_countries=self.app.all_countries()
        for country in list_countries:
            print(country)
    def players_in_team(self):
        
        self.app.players_team()
    def players_from_country(self):
        self.app.player_country()
    def most_points(self):
        self.app.players_most_point()
    def most_goals(self):
        self.app.players_most_goals()
    def execute(self):
        
        self.read_file()
        
        while True:
            command=int(input("command: "))
            if command== 0:
                break
            elif command== 1:
                self.search_player()
            elif command== 2:
                self.teams()
            elif command== 3:
                self.countries()
            elif command== 4:
                self.players_in_team()
            elif command== 5:
                self.players_from_country()
            elif command== 6:
                self.most_points()
            elif command== 7:
                self.most_goals()

Aplication().execute()
