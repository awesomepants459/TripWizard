from flask import Flask, request, render_template
import random
from flask import Blueprint
import sqlite3

'''For the Google Maps Directions'''
import googlemaps
from datetime import datetime
import re

API_KEY = "AIzaSyDW6GhjS9MIL5AY2H9PiT_azChmkqu6Fys"

'''For the NEW Google Maps Directions'''
import requests
import os

bp = Blueprint("amsterdam", __name__)

class site():
  def __init__(self, siteName, siteDesc, siteTime, siteCost, siteAddress, siteCategory):
      self.__name = siteName
      self.__desc = siteDesc
      self.__time = siteTime
      self.__cost = siteCost
      self.__address = siteAddress
      self.__category = siteCategory

  def get_name(self):
      stri = str(self.__name)
      return stri

  def get_desc(self):
      stri = str(self.__desc)
      return stri

  def get_time(self):
      ti = int(self.__time)
      return ti

  def get_cost(self):
      stri = "Cost: $"
      stri += self.__cost
      return stri

  def get_address(self):
      return self.__address

  def get_category(self):
      return self.__category

class day():
    def __init__(self, site1, site2, site3, site4, site5, site6):
        self.__s1 = site1
        self.__s2 = site2
        self.__s3 = site3
        self.__s4 = site4
        self.__s5 = site5
        self.__s6 = site6

    def get_s1(self):
        return self.__s1

    def get_s2(self):
        return self.__s2

    def get_s3(self):
        return self.__s3

    def get_s4(self):
        return self.__s4

    def get_s5(self):
        return self.__s5

    def get_s6(self):
        return self.__s6

    '''This method deals with the way that we chose to handle time. It takes the time input and converts it into regular time.'''
    def time_converter(self, timeNum):
        time = timeNum
        toMinutes = (3/5)
        timeString = str(time)
        length = len(timeString)
        
        if length == 4:
            hour = int(timeString[0])
            hour *= 10
            hour2 = int(timeString[1])
            hour += hour2
            minute = timeString[2]
            if minute !="0":
                numMinute = int(minute)
                numMinute *= 10
                numMinute2 = int(timeString[3])
                numMinute += numMinute2
                minute = numMinute
                minute *= toMinutes
                minute = round(minute)
            else:
                numMinute2 = int(timeString[3])
                if numMinute2 == 0:
                    minute = "00"
                elif numMinute2 == 1:
                    minute = "01"
                elif numMinute2 == 2:
                    minute = "02"
                elif numMinute2 == 3:
                    minute = "03"
                elif numMinute2 == 4:
                    minute = "04"
                elif numMinute2 == 5:
                    minute = "05"
                elif numMinute2 == 6:
                    minute = "06"
                elif numMinute2 == 7:
                    minute = "07"
                elif numMinute2 == 8:
                    minute = "08"
                elif numMinute2 == 9:
                    minute = "09"
            print(str(hour) + ":" + str(minute))
        else:
            hour = int(timeString[0])
            minute = timeString[1]
            if minute !="0":
                numMinute = int(minute)
                numMinute *= 10
                numMinute2 = int(timeString[2])
                numMinute += numMinute2
                minute = numMinute
                minute *= toMinutes
                minute = round(minute)
            else:
                numMinute2 = int(timeString[2])
                if numMinute2 == 0:
                    minute = "00"
                elif numMinute2 == 1:
                    minute = "01"
                elif numMinute2 == 2:
                    minute = "02"
                elif numMinute2 == 3:
                    minute = "03"
                elif numMinute2 == 4:
                    minute = "04"
                elif numMinute2 == 5:
                    minute = "05"
                elif numMinute2 == 6:
                    minute = "06"
                elif numMinute2 == 7:
                    minute = "07"
                elif numMinute2 == 8:
                    minute = "08"
                elif numMinute2 == 9:
                    minute = "09"
        time = str(hour) + ":" + str(minute) + ":"
        return time
            
    def fullDayInformation(self, dayNum):
            '''This method prints out all the information of the itinerary. It puts it all together. '''
            '''Leave hotel: Start of Day'''
            time = 850


            happening = "<table class='itinTable'> <tr class='itinRows'>"

            happening += "<td class='itinCol1'> Day " + str(dayNum) + "</td> </tr> <tr class='itinRows'>"
            happening += "<td class='itinCol1'>" + str(self.time_converter(time)) + "</td>"
            happening += "<td class='itinCol2'> Leave Hotel and go to " + self.__s1.get_name() + ". </td></tr>"

            happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"

            time += 50
    
            '''Arrive at Site 1'''
            happening += "<br> <tr class='itinRows'>"

            happening += "<td class='itinCol1'>" + str(self.time_converter(time)) + "</td>"
            happening += "<td class='itinCol2'> Arrive at " + self.__s1.get_name() + "</td> </tr>"

            s1desc = self.__s1.get_desc()

            happening += "<tr class='itinRows'>"
            happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + s1desc + "</div></td></tr>"
    
            '''Display Address so user can get the route'''
            s1address = self.__s1.get_address()

            happening += "<tr class='itinRows'>"
            happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'> Address: " + s1address + "</div></td></tr>"
    
            '''Account for time spent at the site'''
            time += self.__s1.get_time()
    
            if self.__s2 != 0:
                '''Leave Site 1, go to Site 2'''
                happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"
                time_str = str(self.time_converter(time))

                happening += "<tr class='itinRows'>"
                happening += "<td class='itinCol1'>" + time_str + "</td> <td class='itinCol2'> Leave " + self.__s1.get_name() + " and go to " + self.__s2.get_name() + ".</div> </td> </tr> "

                '''Google Maps from Site 1 to Site 2'''
                s1GMaddress = s1address + " Amsterdam, Netherlands"
                s2GMaddress = self.__s2.get_address() + " Amsterdam, Netherlands"
                gmTime = get_travel_time_minutes(s1GMaddress, s2GMaddress)
                gmTime = gmTime * (10/6)
                gmTime = round(gmTime)
                time += gmTime
                time_str = str(self.time_converter(time))
                gmDir = get_directions(s1GMaddress, s2GMaddress)

                happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + gmDir + "</div></td></tr>"
                happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"
                
                '''Arrive at Site 2'''
                happening += "<br> <tr class='itinRows'>"
                
                happening += "<td class='itinCol1'>" + str(self.time_converter(time)) + "</td>"
                happening += "<td class='itinCol2'> Arrive at " + self.__s2.get_name() + "</td> </tr>"
                
                s2desc = self.__s2.get_desc()
                
                happening += "<tr class='itinRows'>"
                happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + s2desc + "</div></td></tr>"
                    
                '''Display Address so user can get the route'''
                s2address = self.__s2.get_address()
                
                happening += "<tr class='itinRows'>"
                happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'> Address: " + s2address + "</div></td></tr>"

                happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"
                '''Account for time spent at the site'''
                time += self.__s2.get_time()
    
                if self.__s3 != 0:
                    '''Leave Site 2, go to Site 3'''
                    time_str = str(self.time_converter(time))
                    
                    happening += "<tr class='itinRows'>"
                    happening += "<td class='itinCol1'>" + time_str + "</td> <td class='itinCol2'> Leave " + self.__s2.get_name() + " and go to " + self.__s3.get_name() + ".</div> </td> </tr>"
                    
                    '''Google Maps from Site 2 to Site 3'''
                    s2GMaddress = s2address + " Amsterdam, Netherlands"
                    s3GMaddress = self.__s3.get_address() + " Amsterdam, Netherlands"
                    gmTime = get_travel_time_minutes(s2GMaddress, s3GMaddress)
                    gmTime = gmTime * (10/6)
                    gmTime = round(gmTime)
                    time += gmTime
                    time_str = str(self.time_converter(time))
                    gmDir = get_directions(s2GMaddress, s3GMaddress)
                    
                    happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + gmDir + "</div></td></tr>"

                    happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"      
                    '''Arrive at Site 3'''
                    happening += "<br> <tr class='itinRows'>"
                                    
                    happening += "<td class='itinCol1'>" + str(self.time_converter(time)) + "</td>"
                    happening += "<td class='itinCol2'> Arrive at " + self.__s3.get_name() + "</td> </tr>"
                                    
                    s3desc = self.__s3.get_desc()
                                    
                    happening += "<tr class='itinRows'>"
                    happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + s3desc + "</div></td></tr>"
                                        
                    '''Display Address so user can get the route'''
                    s3address = self.__s3.get_address()
                                    
                    happening += "<tr class='itinRows'>"
                    happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'> Address: " + s3address + "</div></td></tr>"
                                        
                    '''Account for time spent at the site'''
                    time += self.__s3.get_time()
                    happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"
                
                    if self.__s4 != 0:
                        '''Leave Site 3, go to Site 4'''
                        time_str = str(self.time_converter(time))
                                            
                        happening += "<tr class='itinRows'>"
                        happening += "<td class='itinCol1'>" + time_str + "</td> <td class='itinCol2'> Leave " + self.__s3.get_name() + " and go to " + self.__s4.get_name() + ".</div> </td> </tr>"
                                            
                        '''Google Maps from Site 3 to Site 4'''
                        s3GMaddress = s3address + " Amsterdam, Netherlands"
                        s4GMaddress = self.__s4.get_address() + " Amsterdam, Netherlands"
                        gmTime = get_travel_time_minutes(s3GMaddress, s4GMaddress)
                        gmTime = gmTime * (10/6)
                        gmTime = round(gmTime)
                        time += gmTime
                        time_str = str(self.time_converter(time))
                        gmDir = get_directions(s3GMaddress, s4GMaddress)
                                            
                        happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + gmDir + "</div></td></tr>"

                        happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"  
                        '''Arrive at Site 4'''
                        happening += "<br> <tr class='itinRows'>"
                                                            
                        happening += "<td class='itinCol1'>" + str(self.time_converter(time)) + "</td>"
                        happening += "<td class='itinCol2'> Arrive at " + self.__s4.get_name() + "</td> </tr>"
                                                            
                        s4desc = self.__s4.get_desc()
                                                            
                        happening += "<tr class='itinRows'>"
                        happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + s4desc + "</div></td></tr>"
                                                                
                        '''Display Address so user can get the route'''
                        s4address = self.__s4.get_address()
                                                            
                        happening += "<tr class='itinRows'>"
                        happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'> Address: " + s4address + "</div></td></tr>"
                                                                
                        '''Account for time spent at the site'''
                        time += self.__s4.get_time()
                        happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"
                
                        if self.__s5 != 0:
                            '''Leave Site 4, go to Site 5'''
                            time_str = str(self.time_converter(time))
                                                
                            happening += "<tr class='itinRows'>"
                            happening += "<td class='itinCol1'>" + time_str + "</td> <td class='itinCol2'> Leave " + self.__s4.get_name() + " and go to " + self.__s5.get_name() + ".</div> </td> </tr>"
                                                
                            '''Google Maps from Site 4 to Site 5'''
                            s4GMaddress = s4address + " Amsterdam, Netherlands"
                            s5GMaddress = self.__s5.get_address() + " Amsterdam, Netherlands"
                            gmTime = get_travel_time_minutes(s4GMaddress, s5GMaddress)
                            gmTime = gmTime * (10/6)
                            gmTime = round(gmTime)
                            time += gmTime
                            time_str = str(self.time_converter(time))
                            gmDir = get_directions(s4GMaddress, s5GMaddress)
                                                
                            happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + gmDir + "</div></td></tr>"

                            happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"
                            '''Arrive at Site 5'''
                            happening += "<br> <tr class='itinRows'>"
                                                                
                            happening += "<td class='itinCol1'>" + str(self.time_converter(time)) + "</td>"
                            happening += "<td class='itinCol2'> Arrive at " + self.__s5.get_name() + "</td> </tr>"
                                                                
                            s5desc = self.__s5.get_desc()
                                                                
                            happening += "<tr class='itinRows'>"
                            happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + s5desc + "</div></td></tr>"
                                                                    
                            '''Display Address so user can get the route'''
                            s5address = self.__s5.get_address()
                                                                
                            happening += "<tr class='itinRows'>"
                            happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'> Address: " + s5address + "</div></td></tr>"
                                                                    
                            '''Account for time spent at the site'''
                            time += self.__s5.get_time()
                            happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"
                
                            if self.__s6 != 0:
                                '''Leave Site 5, go to Site 6'''
                                time_str = str(self.time_converter(time))
                                                    
                                happening += "<tr class='itinRows'>"
                                happening += "<td class='itinCol1'>" + time_str + "</td> <td class='itinCol2'> Leave " + self.__s5.get_name() + " and go to " + self.__s6.get_name() + ".</div> </td> </tr>"
                                                    
                                '''Google Maps from Site 2 to Site 3'''
                                s5GMaddress = s5address + " Amsterdam, Netherlands"
                                s6GMaddress = self.__s6.get_address() + " Amsterdam, Netherlands"
                                gmTime = get_travel_time_minutes(s5GMaddress, s6GMaddress)
                                gmTime = gmTime * (10/6)
                                gmTime = round(gmTime)
                                time += gmTime
                                time_str = str(self.time_converter(time))
                                gmDir = get_directions(s5GMaddress, s6GMaddress)
                                                    
                                happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + gmDir + "</div></td></tr>"

                                happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"                        
                                '''Arrive at Site 6'''
                                happening += "<br> <tr class='itinRows'>"
                                                                    
                                happening += "<td class='itinCol1'>" + str(self.time_converter(time)) + "</td>"
                                happening += "<td class='itinCol2'> Arrive at " + self.__s6.get_name() + "</td> </tr>"
                                                                    
                                s6desc = self.__s6.get_desc()
                                                                    
                                happening += "<tr class='itinRows'>"
                                happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'>" + s6desc + "</div></td></tr>"
                                                                        
                                '''Display Address so user can get the route'''
                                s6address = self.__s6.get_address()
                                                                    
                                happening += "<tr class='itinRows'>"
                                happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'> Address: " + s6address + "</div></td></tr>"
                                                                        
                                '''Account for time spent at the site'''
                                time += self.__s6.get_time()
                            else:
                                happening += "</table>"
                        else:
                            happening += "</table>"
                    else:
                        happening += "</table>"
                else:
                    happening += "</table>"
            else:
                happening += "</table>"
                
            return happening

class itinerary():
    def __init__(self, day1, day2, day3, day4):
        self.__d1 = day1
        self.__d2 = day2
        self.__d3 = day3
        self.__d4 = day4

    def printFullItinerary(self):
        d1full = self.__d1.fullDayInformation(1)
        str = d1full

        if self.__d2 != 0:
            d2full = self.__d2.fullDayInformation(2)
            str += d2full

            if self.__d3 != 0:
                d3full = self.__d3.fullDayInformation(3)
                str += d3full

                if self.__d4 != 0:
                    d4full = self.__d4.fullDayInformation(4)
                    str += d4full
        else:
            '''Dont do anything, there's only one day'''
        return str


def get_travel_time_minutes(origin: str, destination: str) -> int:
    url = "https://routes.googleapis.com/directions/v2:computeRoutes"
    
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY, # Or os.getenv("GOOGLE_MAPS_API_KEY")
        "X-Goog-FieldMask": "routes.duration"
    }
    
    payload = {
        "origin": {"address": origin},
        "destination": {"address": destination},
        "travelMode": "TRANSIT"  # or "WALK" or "DRIVE"
    }
    
    # --- DEBUG PRINT: Let's see what is actually being sent ---
    print(f"🔍 Sending Origin: {origin!r}")
    print(f"🔍 Sending Destination: {destination!r}")
    
    response = requests.post(url, json=payload, headers=headers)
    
    # If it fails, print Google's exact explanation
    if response.status_code != 200:
        print(f"❌ Google API Error Response: {response.text}")
        
    response.raise_for_status()
    
    data = response.json()
    routes = data.get("routes", [])
    if routes:
        duration_str = routes[0].get("duration", "0s")
        seconds = float(duration_str.rstrip("s"))
        return round(seconds / 60)
    else:
        raise ValueError("No route found between the specified locations.")

def get_directions(origin: str, destination: str) -> str:
    url = "https://routes.googleapis.com/directions/v2:computeRoutes"
    
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY,
        "X-Goog-FieldMask": "routes.legs.steps"
    }
    
    payload = {
        "origin": {"address": origin},
        "destination": {"address": destination},
        "travelMode": "TRANSIT",
        "languageCode": "en-US"
    }
    
    response = requests.post(url, json=payload, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        routes = data.get("routes", [])
        if routes:
            steps_list = []
            
            generic_phrases = {
                "turn right", "turn left", 
                "head east", "head west", "head north", "head south",
                "head northeast", "head northwest", "head southeast", "head southwest"
            }
            
            for leg in routes[0].get("legs", []):
                for step in leg.get("steps", []):
                    nav_info = step.get("navigationInstruction", {})
                    instruction = nav_info.get("instructions", "").strip()
                    
                    # 1. Strip out premature "Destination will be on the right/left" notices
                    instruction = re.sub(r'\s+Destination will be on the (right|left)\.?', '', instruction, flags=re.IGNORECASE).strip()
                    
                    # 2. Skip if the instruction is a standalone generic turn/heading
                    if instruction.lower() in generic_phrases:
                        continue
                    
                    # 3. Step duration formatting
                    duration_str = step.get("duration", "")
                    duration_mins = ""
                    if duration_str:
                        seconds = float(duration_str.rstrip("s"))
                        mins = round(seconds / 60)
                        if mins > 0:
                            duration_mins = f" <i>({mins} mins)</i>"
                    
                    # 4. Transit-specific metadata
                    transit_info = step.get("transitDetails")
                    transit_details_html = ""
                    if transit_info:
                        line_info = transit_info.get("transitLine", {})
                        line_name = line_info.get("name", "")
                        num_stops = transit_info.get("numStops", "")
                        headsign = transit_info.get("headsign", "")
                        
                        sub_details = []
                        if line_name:
                            sub_details.append(f"Line: <b>{line_name}</b>")
                        if headsign:
                            sub_details.append(f"Towards: {headsign}")
                        if num_stops:
                            sub_details.append(f"Stops: {num_stops}")
                            
                        if sub_details:
                            transit_details_html = "<br>&nbsp;&nbsp;&nbsp;&nbsp;&bull; " + " | ".join(sub_details)
                    
                    if instruction:
                        full_step = f"• {instruction}{duration_mins}{transit_details_html}"
                        steps_list.append(full_step)
            
            return "<br>".join(steps_list) if steps_list else "Route found, but no step instructions available."
        else:
            return "No route found between these locations."
    else:
        print(f"❌ Google API Error Response: {response.text}")
        response.raise_for_status()

'''Amsterdam Sites Database'''
conn_ams = sqlite3.connect('amsterdam.db')
cursor_ams = conn_ams.cursor()

# Create a table
cursor_ams.execute('''
CREATE TABLE IF NOT EXISTS amsterdam (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_ams.commit()

#insert name, desc, time, ccost, address, category
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Rijksmuseum', 'A world-class museum showcasing Dutch art and history.', '200', '0', 'Museumstraat 1', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Anne Frank House', 'A poignant museum dedicated to the life of Anne Frank.', '200', '0', 'Prinsengracht 263-267', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Van Gogh Museum', 'A museum dedicated to the life and work of Vincent van Gogh.', '200', '0', 'Museumplein 6', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Stedelijk Museum', 'A museum of modern and contemporary art.', '150', '0', 'Museumplein 10', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Vondelpark', 'A large urban park with beautiful gardens, ponds, and playgrounds.', '200', '0', 'Overtoom 185', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Dam Square', 'A historic square in the heart of Amsterdam.', '100', '0', 'Dam 1', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Royal Palace', 'A 17th-century palace on Dam Square.', '150', '0', 'Dam 1', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Nieuwe Kerk', 'A medieval church on Dam Square.', '75', '0', 'Dam 9', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Jordaan District', 'A charming neighborhood with canals, historic houses, and trendy shops.', '175', '0', 'Jordaan', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Red Light District', 'A historic district known for its red-lit windows.', '75', '0', 'De Wallen', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Hermitage Amsterdam', 'A branch of the State Hermitage Museum in St. Petersburg.', '150', '0', 'Amstel 51', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('NEMO Science Museum', 'An interactive science museum for all ages.', '200', '0', 'Oosterdok 2', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('ADAM Lookout', 'A panoramic observation deck on top of a former ferry terminal.', '100', '0', 'Overhoeksplein 5', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Bloemenmarkt', 'A floating flower market on the Singel canal.', '100', '0', 'Singel', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Rembrandtplein', 'A lively square with theaters, cinemas, and restaurants.', '125', '0', 'Rembrandtplein', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Waterlooplein', 'A vibrant market square with flea markets and vintage shops.', '125', '0', 'Waterlooplein', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Begijnhof', 'A historic cloister with charming houses and a peaceful atmosphere.', '75', '0', 'Begijnhof', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Museumplein', 'A square home to several world-class museums.', '200', '0', 'Museumplein', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Westerkerk', 'A 17th-century church with a distinctive tower.', '75', '0', 'Prinsengracht 297', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('ARTIS Royal Zoo', 'The oldest zoo in the Netherlands, featuring a historic aquarium and planetarium.', '300', '25', 'Plantage Kerklaan 38-40', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('National Maritime Museum', 'A museum exploring Dutch maritime history housed in a former naval storehouse.', '350', '18', 'Kattenburgerplein 1', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Hortus Botanicus Amsterdam', 'One of the oldest botanical gardens in the world, featuring rare plants and historic greenhouses.', '150', '12', 'Plantage Middenlaan 2a', 'nature')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('EYE Filmmuseum', 'A striking contemporary film institute and museum situated on the banks of the IJ river.', '200', '15', 'IJpromenade 1', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Oude Kerk', 'Amsterdam oldest building and parish church, now a contemporary art and heritage space.', '100', '12', 'Oudekerksplein 23', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Magere Brug', 'A picturesque iconic double-leaf wooden drawbridge crossing the Amstel River.', '50', '0', 'Kerkstraat', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Amsterdamse Bos', 'A massive sprawling artificial forest park offering lakes, trails, and recreational facilities.', '500', '0', 'Nieuwe Meerlaan 1', 'nature')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Our Lord in the Attic', 'A remarkably preserved 17th-century canal house featuring a clandestine Catholic church in the attic.', '100', '16', 'Oudezijds Voorburgwal 40', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('NDSM Wharf', 'A vibrant former shipyard turned creative cultural hub with street art, studios, and restaurants.', '400', '0', 'NDSM-Plein 85', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Sarphatipark', 'An elegant English-style public park located in the vibrant De Pijp neighborhood.', '100', '0', 'Sarphatipark', 'nature')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Museum Willet-Holthuysen', 'A stately 17th-century canal mansion showcasing period rooms and a formal garden.', '125', '12', 'Herengracht 605', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Moco Museum', 'A boutique museum showcasing modern, contemporary, and street art masterpieces.', '100', '22', 'Honthorststraat 20', 'family')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Tropenmuseum', 'A vast ethnographic museum exploring world cultures and human history.', '300', '16', 'Linnaeusstraat 2', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Museum Van Loon', 'A magnificent canal house and private residence offering a glimpse into Amsterdam patrician life.', '125', '12', 'Keizersgracht 672', 'historical')")
cursor_ams.execute("INSERT INTO amsterdam VALUES ('Rembrandt House Museum', 'The former home and studio where the master painter Rembrandt lived and worked.', '150', '15', 'Jodenbreestraat 4', 'historical')")

cursor_ams.execute("SELECT * FROM amsterdam")
ams_sites = cursor_ams.fetchall()
amsterdam_sites = []
conn_ams.close()

AMS_siteNames = []

for i in ams_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    amsterdam_sites.append(newsite)
    AMS_siteNames.append(sName)

def gen_AMSitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in AMS_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = AMS_siteNames.index(item)
            newSiteList.append(amsterdam_sites[locator])

    '''Day Sort - sort the sites into days'''
    day1List = []
    day2List = []
    day3List = []
    day4List = []
    messed_up = False

    if daynum == 1 and len(siteList) >= 1:
        for item in newSiteList:
            day1List.append(item)     

    elif daynum == 2 and len(siteList) >= 2:
        while newSiteList:
            item = newSiteList.pop(0)
            day1List.append(item)
            if newSiteList:
                item = newSiteList.pop(0)
                day2List.append(item)

    elif daynum == 3 and len(siteList) >= 3:
        while newSiteList:
            item = newSiteList.pop(0)
            day1List.append(item)
            if newSiteList:
                item = newSiteList.pop(0)
                day2List.append(item)
                if newSiteList:
                    item = newSiteList.pop(0)
                    day3List.append(item)

    elif daynum == 4 and len(siteList) >= 4:
        while newSiteList:
            item = newSiteList.pop(0)
            day1List.append(item)
            if newSiteList:
                item = newSiteList.pop(0)
                day2List.append(item)
                if newSiteList:
                    item = newSiteList.pop(0)
                    day3List.append(item)
                    if newSiteList:
                        item = newSiteList.pop(0)
                        day4List.append(item)
    else:
        errorMsg = "Too few days for the sites selected!"
        messed_up = True

    '''First Day Block - there has to be sites in the first day, make the class.'''
    site1 = day1List.pop(0)
    if day1List:
        site2 = day1List.pop(0)
        if day1List:
            site3 = day1List.pop(0)
            if day1List:
                site4 = day1List.pop(0)
                if day1List:
                    site5 = day1List.pop(0)
                    if day1List:
                        site6 = day1List.pop(0)
                    else: 
                        site6 = 0
                else:
                    site5 = 0
                    site6 = 0
            else:
                site4 = 0
                site5 = 0
                site6 = 0
        else:
            site3 = 0
            site4 = 0
            site5 = 0
            site6 = 0
    else:
        site2 = 0
        site3 = 0
        site4 = 0
        site5 = 0
        site6 = 0

    firstDay = day(site1, site2, site3, site4, site5, site6)

    '''Second Day Block - if there's sites, we make the class, if not it's a zero.'''
    if day2List:
        site1 = day2List.pop(0)
        if day2List:
            site2 = day2List.pop(0)
            if day2List:
                site3 = day2List.pop(0)
                if day2List:
                    site4 = day2List.pop(0)
                    if day2List:
                        site5 = day2List.pop(0)
                        if day2List:
                            site6 = day2List.pop(0)
                        else:
                            site6 = 0
                    else:
                        site5 = 0
                        site6 = 0
                else:
                    site4 = 0
                    site5 = 0
                    site6 = 0
            else:
                site3 = 0
                site4 = 0
                site5 = 0
                site6 = 0
        else:
            site2 = 0
            site3 = 0
            site4 = 0
            site5 = 0
            site6 = 0
    else:
        site1 = 0
        site2 = 0
        site3 = 0
        site4 = 0
        site5 = 0
        site6 = 0

    if site1 != 0:
        secondDay = day(site1, site2, site3, site4, site5, site6)
    else:
        secondDay = 0

    '''Third Day Block - if there's sites, we make the class, if not it's a zero.'''
    if day3List:
        site1 = day3List.pop(0)
        if day3List:
            site2 = day3List.pop(0)
            if day3List:
                site3 = day3List.pop(0)
                if day3List:
                    site4 = day3List.pop(0)
                    if day3List:
                        site5 = day3List.pop(0)
                        if day3List:
                            site6 = day3List.pop(0)
                        else:
                            site6 = 0
                    else:
                        site5 = 0
                        site6 = 0
                else:
                    site4 = 0
                    site5 = 0
                    site6 = 0
            else:
                site3 = 0
                site4 = 0
                site5 = 0
                site6 = 0
        else:
            site2 = 0
            site3 = 0
            site4 = 0
            site5 = 0
            site6 = 0
    else:
        site1 = 0
        site2 = 0
        site3 = 0
        site4 = 0
        site5 = 0
        site6 = 0
    
    if site1 != 0:
        thirdDay = day(site1, site2, site3, site4, site5, site6)
    else:
        thirdDay = 0

    '''Fourth Day Block - if there's sites, we make the class, if not it's a zero.'''
    if day4List:
        site1 = day4List.pop(0)
        if day4List:
            site2 = day4List.pop(0)
            if day4List:
                site3 = day4List.pop(0)
                if day4List:
                    site4 = day4List.pop(0)
                    if day4List:
                        site5 = day4List.pop(0)
                        if day4List:
                            site6 = day4List.pop(0)
                        else:
                            site6 = 0
                    else:
                        site5 = 0
                        site6 = 0
                else:
                    site4 = 0
                    site5 = 0
                    site6 = 0
            else:
                site3 = 0
                site4 = 0
                site5 = 0
                site6 = 0
        else:
            site2 = 0
            site3 = 0
            site4 = 0
            site5 = 0
            site6 = 0
    else:
        site1 = 0
        site2 = 0
        site3 = 0
        site4 = 0
        site5 = 0
        site6 = 0
    
    if site1 != 0:
        fourthDay = day(site1, site2, site3, site4, site5, site6)
    else:
        fourthDay = 0    

    if messed_up:
        myItinerary = errorMsg
    else:
        myItinerary = itinerary(firstDay, secondDay, thirdDay, fourthDay)

    return myItinerary



@bp.route('/AMS_itingen', methods=['POST'])
def AMS_itingen():
    if request.method == 'POST':
        '''Grab the selected sites and days from the manual survey'''
        siteList = request.form.getlist('sites')
        days = int(request.form['days'])

        createdItinerary = gen_AMSitin(siteList, days)
        itin = createdItinerary.printFullItinerary()

        for item in siteList:
            print(item)

        return render_template('itinerary.html', itin=itin)
    else:
        return render_template('amsterdam.html')