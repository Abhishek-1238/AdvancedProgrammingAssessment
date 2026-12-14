#Main file combining all the modules

#importing RoutePlanner class from route.py
from route import RoutePlanner

planner = RoutePlanner()

#Adding locations
planner.add_location("Warehouse")
planner.add_location("Shop")
planner.add_location("Hospital")
planner.add_location("School")

#Adding routes
planner.add_route("Warehouse", "Shop", 10)
planner.add_route("Warehouse", "Hospital", 15)
planner.add_route("Shop", "School", 12)

planner.display_network()

#Adding deliveries
planner.add_delivery("Parcel A")
planner.add_delivery("Parcel B")

#added priority parcels
planner.add_delivery("Priority Parcel A", True)
planner.add_delivery("Priority Parcel B", True)

planner.process_delivery()
planner.process_delivery()
planner.process_delivery()
planner.process_delivery()


planner.save_routes("routesV2.json")


#Importing the saved file into a new planner
restored = RoutePlanner()

if restored.load_routes("routes.json"):
    print("Routes imported:")
    restored.display_network()