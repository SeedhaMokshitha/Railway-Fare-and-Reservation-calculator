
# Railway Fare and Reservation Calculator

def calculate_distance_fare(distance):
    # Sample distance slabs (per km)
    if distance <= 100:
        return distance * 1.50
    elif distance <= 300:
        return (100 * 1.50) + ((distance - 100) * 1.30)
    else:
        return (100 * 1.50) + (200 * 1.30) + ((distance - 300) * 1.10)


def calculate_class_fare(base_fare, travel_class):
    if travel_class == 1:
        return base_fare * 2.0
    elif travel_class == 2:
        return base_fare * 1.5
    else:
        return base_fare


def calculate_concession(fare, age):
    if age <= 5:
        return 0
    elif age <= 12:
        return fare * 0.50
    elif age >= 60:
        return fare * 0.20
    else:
        return 0


def main():
    print("===== Railway Fare and Reservation Calculator =====")

    distance = int(input("Enter journey distance in km: "))

    if distance <= 0:
        print("Invalid distance!")
        return

    print("\nTravel Classes:")
    print("1. First Class")
    print("2. AC Class")
    print("3. Sleeper Class")

    travel_class = int(input("Select travel class (1-3): "))

    if travel_class not in [1, 2, 3]:
        print("Invalid travel class!")
        return

    class_names = {
        1: "First Class",
        2: "AC Class",
        3: "Sleeper Class"
    }

    if travel_class == 1:
        reservation_fee = 100
    elif travel_class == 2:
        reservation_fee = 80
    else:
        reservation_fee = 40

    passengers = int(input("Enter number of passengers: "))

    if passengers <= 0:
        print("Invalid passenger count!")
        return

    total_fare = 0
    total_cancel_penalty = 0

    for i in range(1, passengers + 1):
        print("\nPassenger", i)

        name = input("Enter passenger name: ")
        age = int(input("Enter passenger age: "))

        if age < 0:
            print("Invalid age!")
            return

        base_fare = calculate_distance_fare(distance)
        class_fare = calculate_class_fare(base_fare, travel_class)

        concession = calculate_concession(class_fare, age)
        final_base_fare = class_fare - concession

        # Children below 5 pay no fare in this sample policy
        if age <= 5:
            reservation = 0
        else:
            reservation = reservation_fee

        ticket_fare = final_base_fare + reservation

        print("Passenger Name:", name)
        print("Travel Class:", class_names[travel_class])
        print("Base Fare:", round(class_fare, 2))
        print("Concession:", round(concession, 2))
        print("Reservation Fee:", reservation)
        print("Ticket Fare:", round(ticket_fare, 2))

        cancel = input("Cancel this ticket? (yes/no): ").lower()

        if cancel == "yes":
            # Sample cancellation penalty: 25% of base fare
            penalty = final_base_fare * 0.25 + reservation
            refund = ticket_fare - penalty

            print("Cancellation Penalty:", round(penalty, 2))
            print("Refund Amount:", round(refund, 2))

            total_cancel_penalty += penalty
        else:
            total_fare += ticket_fare

    print("\n===== Final Summary =====")
    print("Travel Distance:", distance, "km")
    print("Travel Class:", class_names[travel_class])
    print("Number of Passengers:", passengers)
    print("Total Confirmed Fare:", round(total_fare, 2))
    print("Total Cancellation Penalty:", round(total_cancel_penalty, 2))
    print("Total Amount Payable:", round(total_fare, 2))


main()
