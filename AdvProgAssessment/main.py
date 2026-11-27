from route import RoutePlanner

planner = RoutePlanner()

planner.add_location("Warehouse")
planner.add_location("Shop")
planner.add_location("Hospital")
planner.add_location("School")

planner.add_route("Warehouse", "Shop", 10)
planner.add_route("Warehouse", "Hospital", 15)
planner.add_route("Shop", "School", 12)

planner.display_network()

planner.add_delivery("Parcel A")
planner.add_delivery("Parcel B")

planner.process_delivery()

planner.save_routes("routes.json")