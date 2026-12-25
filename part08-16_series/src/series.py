# Write your solution here:
class Series:
    def __init__(self, title:str, seasons: int, genres_list:list):
        self.title=title
        self.seasons=seasons
        self.genres_list=genres_list
        self.rates=[]
    def __str__(self):
        line1=f"{self.title} ({self.seasons} seasons)"
        line2=f"genres: {", ".join(self.genres_list)}"
        if len(self.rates)==0:
            line3="no ratings"
        else:
            line3=f"{len(self.rates)} ratings, average {(sum(self.rates)/len(self.rates)):.1f} points"
        lines_list=[line1, line2, line3]
        lines="\n".join(lines_list)
        return lines
    def rate(self,rating: int):
        self.rates.append(rating)
        return self.rates
def minimum_grade(rating: float, series_list: list):
    series_result=[]
    for series in series_list:
        if series.rates[0]>=rating:
            series_result.append(series)
    return series_result
def includes_genre(genre: str, series_list: list):
    result=[]
    for series in series_list:
        if genre in series.genres_list:
            result.append(series)
    return result
if __name__ == "__main__":
    s1 = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
    s1.rate(5)

    s2 = Series("South Park", 24, ["Animation", "Comedy"])
    s2.rate(3)

    s3 = Series("Friends", 10, ["Romance", "Comedy"])
    s3.rate(2)

    series_list = [s1, s2, s3]

    print("a minimum grade of 4.5:")
    for series in minimum_grade(4.5, series_list):
        print(series.title)

    print("genre Comedy:")
    for series in includes_genre("Comedy", series_list):
        print(series.title)




