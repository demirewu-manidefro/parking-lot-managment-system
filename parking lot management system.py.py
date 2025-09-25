import time

class ParkingLot:
    def __init__(self, capacity, fee_per_hour):
        self.capacity = capacity
        self.stack = []
        self.queue = []
        self.parking_spots = [{"spot_id": i + 1, "available": True} for i in range(capacity)]
        self.fee_per_hour = fee_per_hour
        self.parked_time = {}

    def selection_sort_spots(self):
        n = len(self.parking_spots)
        for i in range(n):
            min_index = i
            for j in range(i + 1, n):
                if self.parking_spots[j]["spot_id"] < self.parking_spots[min_index]["spot_id"]:
                    min_index = j
            self.parking_spots[i], self.parking_spots[min_index] = self.parking_spots[min_index], self.parking_spots[i]

    def find_available_spot(self):
        self.selection_sort_spots()
        for spot in self.parking_spots:
            if spot["available"]:
                return spot
        return None

    def add_car_to_queue(self, car_id):
        self.queue.append(car_id)
        print(f"Car {car_id} is added to the queue.")

    def park_car(self, car_id):
        if any(car["car_id"] == car_id for car in self.stack):
            print(f"Car {car_id} is already parked.")
            return

        if len(self.stack) >= self.capacity:
            self.add_car_to_queue(car_id)
            return

        available_spot = self.find_available_spot()
        if available_spot:
            available_spot["available"] = False
            self.stack.append({"car_id": car_id, "spot_id": available_spot["spot_id"]})
            self.parked_time[car_id] = time.time()
            print(f"Car {car_id} is parked at spot {available_spot['spot_id']}.")
        else:
            self.add_car_to_queue(car_id)

    def exit_car(self, car_id):
        car_info = next((car for car in self.stack if car["car_id"] == car_id), None)
        if car_info:
            self.stack.remove(car_info)
            for spot in self.parking_spots:
                if spot["spot_id"] == car_info["spot_id"]:
                    spot["available"] = True
                    break

            parked_duration = time.time() - self.parked_time[car_id]
            parked_hours = parked_duration / 3600
            payment_due = round(parked_hours * self.fee_per_hour, 2)
            print(f"Car {car_id} has exited. Total payment: {payment_due} units.")
            del self.parked_time[car_id]

            if self.queue:
                next_car = self.queue.pop(0)
                self.park_car(next_car)
        else:
            print(f"Car {car_id} is not found in the parking lot.")

    def display_status(self):
        print("\n--- Parking Lot Status ---")
        print(f"Capacity: {self.capacity}")
        print(f"Available Spots: {[spot['spot_id'] for spot in self.parking_spots if spot['available']]}")
        print(f"Cars in Parking: {[car['car_id'] for car in self.stack]}")
        print(f"Cars in Queue: {self.queue}")
        print("---------------------------\n")


def main():
    print("Welcome to the Parking Lot Management System")
    capacity = int(input("Enter the capacity of the parking lot: "))
    fee_per_hour = float(input("Enter the fee per hour for parking: "))

    parking_lot = ParkingLot(capacity, fee_per_hour)

    while True:
        print("\nOptions:")
        print("1. Park a car")
        print("2. Exit a car")
        print("3. Display parking lot status")
        print("4. Exit the program")

        choice = input("Enter your choice (1/2/3/4): ")

        if choice == "1":
            car_id = input("Enter the 6-digit car ID to park: ")
            if len(car_id) != 6 or not car_id.isdigit():
                print("Invalid car ID. It must be a 6-digit number.")
                continue
            parking_lot.park_car(car_id)
        elif choice == "2":
            car_id = input("Enter the car ID to exit: ")
            parking_lot.exit_car(car_id)
        elif choice == "3":
            parking_lot.display_status()
        elif choice == "4":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
