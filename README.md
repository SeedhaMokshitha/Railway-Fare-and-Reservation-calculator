# Railway-Fare-and-Reservation-calculator
# Case Study: Railway Fare and Reservation Calculator

## Problem Statement
Develop a Python program to calculate railway ticket fares for multiple passengers based on journey distance, travel class, age-based concessions, reservation fees, and cancellation penalties.

## Objectives
- Calculate fares based on distance slabs.
- Apply different charges for travel classes.
- Provide age-based concessions.
- Add reservation fees.
- Calculate cancellation penalties and refunds.
- Display passenger-wise fare details and a final summary.

## Assumptions
1. Distance is entered in kilometers.
2. First Class multiplier is 2.0.
3. AC Class multiplier is 1.5.
4. Sleeper Class multiplier is 1.0.
5. Passengers aged 5 or below pay no base fare or reservation fee.
6. Passengers aged 6–12 receive a 50% concession.
7. Passengers aged 60 and above receive a 20% concession.
8. Reservation fees are ₹100 for First Class, ₹80 for AC Class, and ₹40 for Sleeper Class.
9. Cancellation penalty is 25% of the fare after concession, plus the reservation fee.
10. These are sample rules for this academic program, not actual railway policies.

## Algorithm
1. Start the program.
2. Read journey distance.
3. Validate the distance.
4. Display available travel classes.
5. Read and validate the travel class.
6. Set reservation fee according to travel class.
7. Read the number of passengers.
8. For each passenger:
   - Read passenger name and age.
   - Calculate distance-based fare.
   - Apply travel class multiplier.
   - Calculate age concession.
   - Add reservation fee.
   - Display ticket fare.
   - Ask whether the ticket is cancelled.
   - If cancelled, calculate penalty and refund.
   - Otherwise, add the fare to confirmed total.
9. Display total confirmed fare and cancellation penalties.
10. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Enter journey distance/]
    B --> C{Distance valid?}
    C -- No --> D[Display error]
    D --> Z([End])
    C -- Yes --> E[Select travel class]
    E --> F{Class valid?}
    F -- No --> G[Display error]
    G --> Z
    F -- Yes --> H[Set reservation fee]
    H --> I[/Enter passenger count/]
    I --> J{Count valid?}
    J -- No --> G
    J -- Yes --> K[Initialize totals]
    K --> L[Read passenger name and age]
    L --> M[Calculate distance fare]
    M --> N[Apply class multiplier]
    N --> O[Calculate age concession]
    O --> P[Add reservation fee]
    P --> Q{Cancel ticket?}
    Q -- Yes --> R[Calculate penalty and refund]
    R --> S[Update cancellation total]
    Q -- No --> T[Update confirmed fare]
    S --> U{More passengers?}
    T --> U
    U -- Yes --> L
    U -- No --> V[Display final summary]
    V --> Z
```

## Pseudocode

```text
START

INPUT distance
IF distance <= 0
    DISPLAY "Invalid distance"
    STOP
END IF

DISPLAY travel classes
INPUT travel_class

IF travel_class is invalid
    DISPLAY "Invalid travel class"
    STOP
END IF

SET reservation fee based on travel class
INPUT number of passengers

IF passengers <= 0
    DISPLAY "Invalid passenger count"
    STOP
END IF

SET total_fare = 0
SET total_penalty = 0

FOR each passenger
    INPUT name, age

    CALCULATE distance fare
    APPLY class multiplier
    CALCULATE age concession
    CALCULATE final fare
    ADD reservation fee

    DISPLAY passenger fare

    INPUT cancellation choice

    IF ticket is cancelled
        CALCULATE penalty
        CALCULATE refund
        ADD penalty to cancellation total
    ELSE
        ADD fare to confirmed total
    END IF
END FOR

DISPLAY total confirmed fare
DISPLAY total cancellation penalty
DISPLAY total payable

STOP
```

## Python Source Code

See `railway_fare_calculator.py` in this folder.

## Test Cases

| Test | Input | Expected Result |
|---|---|---|
| 1 | 150 km, Sleeper, 1 passenger aged 25, not cancelled | Fare = ₹255 |
| 2 | 150 km, AC, passenger aged 10 | 50% concession applied |
| 3 | 150 km, First Class, passenger aged 65 | 20% concession applied |
| 4 | 150 km, Sleeper, passenger aged 30, cancelled | Penalty and refund calculated |
| 5 | Distance = 0 | Invalid distance message |
| 6 | Invalid class = 5 | Invalid travel class message |
| 7 | Passenger count = 0 | Invalid passenger count message |

## Sample Output

```text
===== Railway Fare and Reservation Calculator =====
Enter journey distance in km: 150

Travel Classes:
1. First Class
2. AC Class
3. Sleeper Class
Select travel class (1-3): 3
Enter number of passengers: 1

Passenger 1
Enter passenger name: Ravi
Enter passenger age: 25

Passenger Name: Ravi
Travel Class: Sleeper Class
Base Fare: 215.0
Concession: 0
Reservation Fee: 40
Ticket Fare: 255.0
Cancel this ticket? (yes/no): no

===== Final Summary =====
Travel Distance: 150 km
Travel Class: Sleeper Class
Number of Passengers: 1
Total Confirmed Fare: 255.0
Total Cancellation Penalty: 0
Total Amount Payable: 255.0
```

## Conclusion

The Railway Fare and Reservation Calculator successfully calculates passenger fares using distance slabs, travel classes, age-based concessions, reservation charges, and cancellation penalties. It demonstrates the use of Python conditional statements, loops, functions, arithmetic operations, and input validation in a practical application.
