# Nathan Wibowo Student ID: 011724213

import csv
import datetime
from packages import Package
from trucks import Truck
from hash_table import *


## reading csvs and adding them to lists
with open('csv/addresses.csv') as ad:
    address_list = list(csv.reader(ad))

with open('csv/distances.csv') as dis:
    distance_list = list(csv.reader(dis))

##adding packages csv to hash table
def load_packages(filepath):
    with open(filepath) as f:
        reader = csv.reader(f)
        for row in reader:
            if not row[0].isdigit():
                continue
            new_package = Package(package_id=int(row[0]),address=row[1], city=row[2],state=row[3],zip_code=row[4],deadline=row[5],weight=row[6],notes=row[7],status="At hub",delivery_time=None)
            insert(new_package)

load_packages("csv/packages.csv")

##determines distance between two addresses
def distance_in_between(x_value,y_value):
    between = distance_list[x_value][y_value]
    if between == '':
        between = distance_list[y_value][x_value]
    return float(between)

##finds index of address
def get_address(address):
    for row in address_list:
        if row[2] == address:
            return int(row[0])

## initialization of trucks
truck_one = Truck(capacity=16,speed=18,load=None,packages=[1, 13, 14, 15, 16, 19, 20, 29, 31, 34, 37, 40],mileage=0.0, address= "4001 South 700 East",depart_time=datetime.timedelta(hours=8))
truck_two = Truck(capacity=16,speed=18,load=None,packages=[3, 6, 11, 18, 22, 23, 25, 27, 30, 35, 36, 38],mileage=0.0, address= "4001 South 700 East",depart_time=datetime.timedelta(hours=9,minutes=5))
truck_three = Truck(capacity=16,speed=18,load=None,packages=[2, 4, 5, 7, 8, 9, 10, 12, 17, 21, 24, 26, 28, 32, 33, 39],mileage=0.0, address= "4001 South 700 East",depart_time=datetime.timedelta(hours=9))

##nearest neighbor function
def package_delivery(truck:Truck):
    not_delivered = []
    for package_id in truck.packages:
        package = lookup(package_id)
        not_delivered.append(package)
        package.departure_time = truck.depart_time
        
    truck.packages.clear()
    
    while len(not_delivered) > 0:
        next_address = 1000
        next_package = None
        for package in not_delivered:
            # determines distance between truck and each package
            gap = distance_in_between(get_address(truck.address),get_address(package.address))
            if gap <= next_address:
                # moves truck to nearest location
                next_address = gap
                next_package = package
        #nearest package is added to truck shipping list
        truck.packages.append(next_package)
        not_delivered.remove(next_package)
        #mileage of truck based on distance driven
        truck.mileage += next_address
        truck.address = next_package.address
        # Time taken to drive to next package
        truck.time += datetime.timedelta(hours=next_address / 18)
        next_package.delivery_time = truck.time
    return truck

#determines total distance of truck delivery intinerary
def total_distance(p_list):
    current_point = "4001 South 700 East"
    total_miles = 0
    for p in p_list:
        total_miles+=distance_in_between(get_address(current_point),get_address(p.address))
        current_point = p.address
    total_miles += distance_in_between(get_address(current_point),get_address("4001 South 700 East"))
    return total_miles

#optimizes current route using 2-opt
def delivery_optimization(truck:Truck):
    route = list(truck.packages)
    improved = True
    while improved == True:
        improved = False
        for i in range(len(route)):
            for j in range(i+1,len(route)):
                # reverses segment using slice notation to create new route(1st slice is everything before segment, 2nd is segment reversed, and last slice is everything outside of segment)
                new_route = route[:i] + route[i:j+1][::-1] + route[j+1:]
                # if new route is faster than current route, new route is used
                if total_distance(new_route) < total_distance(route):
                    route = new_route
                    improved = True
    truck.packages = route
    truck.mileage = 0.0
    truck.address = "4001 South 700 East"
    truck.time = truck.depart_time
    for package in route:
        dist = distance_in_between(get_address(truck.address), get_address(package.address))
        truck.mileage += dist
        truck.address = package.address
        truck.time += datetime.timedelta(hours=dist / 18)
        package.delivery_time = truck.time


# packages are delivered 

delivery_optimization(package_delivery(truck_one))

delivery_optimization(package_delivery(truck_two))

truck_three.depart_time = min(truck_one.time,truck_two.time)
delivery_optimization(package_delivery(truck_three))

if __name__ == "__main__":
    #UI
    print(f"WGU Parcel Service\n Each Truck has the following total mileage:\n Truck 1:{truck_one.mileage}\n Truck 2:{truck_two.mileage}\n Truck 3:{truck_three.mileage}\n Total mileage:{truck_one.mileage + truck_two.mileage + truck_three.mileage}")

    try:
        user_time = input("Please enter a time to check status of package(s). Use the following format, HH:MM:SS")
        (h, m, s) = user_time.split(":")
        convert_timedelta = datetime.timedelta(hours=int(h), minutes=int(m), seconds=int(s))
        # user will be asked if they want to see the status of all packages or only one
        second_input = input("To view the status of an individual package please type 'solo'. For a rundown of all"
                                    " packages please type 'all'.")
        # If user enters "solo", the program will ask for one package ID
        if second_input == "solo":
                    try:
                        # user will be asked to input a package ID. Invalid entry will cause the program to quit
                        solo_input = input("Enter the numeric package ID")
                        package = lookup(int(solo_input))
                        package.update_status(convert_timedelta)
                        print(package)
                    except ValueError:
                        print("Entry invalid. Closing program.")
                        exit()
                # If user types "all", the program will display all package information at once
        elif second_input == "all":
            try:
                for packageID in range(1, 41):
                        package = lookup(packageID)
                        package.update_status(convert_timedelta)
                        print(package)
            except ValueError:
                    print("Entry invalid. Closing program.")
                    exit()
        else:
            exit()
    except ValueError:
        print("Entry invalid. Closing program.")
        exit()

