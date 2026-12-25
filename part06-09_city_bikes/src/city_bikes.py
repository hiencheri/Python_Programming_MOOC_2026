# tee ratkaisu tänne
# Write your solution here
import math
def get_station_data(filename: str):
    dic={}
    with open(filename) as file:
        for row in file:
            line=row.strip().split(";")
            if line[0]=="Longitude":
                continue
            dic[line[3]]=(float(line[0]),float(line[1]))
        return dic
def distance(stations: dict, station1: str, station2: str):
    longitude1=stations[station1][0]
    longitude2=stations[station2][0]
    latitude1=stations[station1][1]
    latitude2=stations[station2][1]
    x_km = (longitude1 - longitude2) * 55.26
    y_km = (latitude1 - latitude2) * 111.2
    distance_km = math.sqrt(x_km**2 + y_km**2)
    return distance_km
def greatest_distance(stations: dict):
    list_stations=[]
    for key in stations:
        list_stations.append(key)
    greatest=0
    station1_max=""
    station2_max=""
    for i in range(len(list_stations)-1):
        for j in range(i+1,len(list_stations)):
            distance_12=distance(stations, list_stations[i], list_stations[j])
            if distance_12>greatest:
                greatest=distance_12
                station1_max=list_stations[i]
                station2_max=list_stations[j]
    return station1_max,station2_max, greatest

if __name__=="__main__":
    stations = get_station_data('stations1.csv')
    station1, station2, greatest = greatest_distance(stations)
    print(station1, station2, greatest)