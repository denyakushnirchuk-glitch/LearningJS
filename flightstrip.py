import time
#Flightstrip CLI app

EXITVALUE = 0

inbound = {

}

outbound = {

}


def showInbounds():
    for callsign, details in inbound.items():
        print(f"Callsign: {callsign}")
        for d in details:
            print(f"  {d}")
            print()
 
def showOutbounds():
    for callsign, details in outbound.items():
        print(f"Callsign: {callsign}")
        for d in details:
            print(f"  {d}")
            print()

while EXITVALUE == 0:
    print("Add Inbound (I) Or add Outbound (O) Or Print arrivals (A) Or Print Departures (D) Or Quit (Q)")
    
    decision = input(":")

    if decision.upper() == "I":
        Callsign = input("Callsign: ")
        Arrival = input("STAR: ")
        crzalt = input("Altitude: ")
        arriving = input("Arrival ICAO: ")
        position = input("Number to land:")
        time.sleep(1)
        inbound.update({Callsign : [f"STAR: {Arrival}//", f"Cruise ALT: {crzalt}//", f"Airport: {arriving}//", f"Number: {position}//"]})
    
    
    elif decision.upper() == "O":
        Callsign = input("Callsign: ")
        Departure = input("SID: ")
        crzalt = input("Altitude: ")
        arriving = input("Arrival ICAO: ")
        position = input("Number for clrnc:")
        time.sleep(1)
        outbound.update({Callsign : [f"SID: {Departure}//", f"Cruise ALT: {crzalt}//", f"Airport: {arriving}//", f"Number: {position}//"]})

    elif decision.upper() == "A":
        showInbounds()
    elif decision.upper() == "D":
        showOutbounds()
    elif decision.upper() == "Q":
        EXITVALUE = 1
    else:
        print("Choose valid point")
        