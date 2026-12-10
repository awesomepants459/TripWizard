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

bp = Blueprint("manual", __name__)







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

    def fullDayInformation(self, dayNum, cityStrName):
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
                s1GMaddress = s1address + cityStrName
                s2GMaddress = self.__s2.get_address() + cityStrName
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
                    s2GMaddress = s2address + cityStrName
                    s3GMaddress = self.__s3.get_address() + cityStrName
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
                        s3GMaddress = s3address + cityStrName
                        s4GMaddress = self.__s4.get_address() + cityStrName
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
                            s4GMaddress = s4address + cityStrName
                            s5GMaddress = self.__s5.get_address() + cityStrName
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
                                s5GMaddress = s5address + cityStrName
                                s6GMaddress = self.__s6.get_address() + cityStrName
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
                                happening += "<td class'itinCol1'></td> <td class='itinCol2'> <div class='itinGreyBit'> Address: " + s6address + "</div></td></tr></table>"
                                                                        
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
    
    response = requests.post(url, json=payload, headers=headers)
        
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
        response.raise_for_status()

class itinerary():
    def __init__(self, day1, day2, day3, day4):
        self.__d1 = day1
        self.__d2 = day2
        self.__d3 = day3
        self.__d4 = day4

    def printFullItinerary(self, cityStrName):
        d1full = self.__d1.fullDayInformation(1, cityStrName)
        str = d1full

        if self.__d2 != 0:
            d2full = self.__d2.fullDayInformation(2, cityStrName)
            str += d2full

            if self.__d3 != 0:
                d3full = self.__d3.fullDayInformation(3, cityStrName)
                str += d3full

                if self.__d4 != 0:
                    d4full = self.__d4.fullDayInformation(4, cityStrName)
                    str += d4full
        else:
            '''Dont do anything, there's only one day'''
        return str

    


'''Now for the tedious part, gathering all the sites for all the cities.'''

'''Berlin Sites Database'''
conn = sqlite3.connect('berlin.db')
cursor = conn.cursor()

# Create a table
cursor.execute('''
CREATE TABLE IF NOT EXISTS berlin (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn.commit()

#insert name, desc, time, ccost, address, category

cursor.execute("INSERT INTO berlin VALUES ('Brandenburg Gate', 'A historic landmark symbolizing peace and unity', '25', '0', 'Pariser Platz', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('East Side Gallery', 'The longest remaining section of the Berlin Wall, adorned with colorful murals.', '75', '0', 'Mühlenstraße 79-81', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Reichstag Building', 'The seat of the German Parliament, offering panoramic views of Berlin.', '200', '0', 'Platz der Republik 1', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Berlin Wall Memorial', 'A poignant reminder of the Cold War division of Berlin.', '150', 'o', 'Bernauer Straße 111', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Museum Island', 'A UNESCO World Heritage Site housing five world-class museums.', '400', '5', 'Museum Island', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Berlin Cathedral', 'A magnificent Baroque cathedral with stunning interior and exterior.', '100', '5', 'Am Lustgarten 4', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Checkpoint Charlie', 'A former border crossing point between East and West Berlin.', '25', '0', 'Friedrichstraße 43-45', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Tiergarten Park', 'A vast urban park with diverse flora, fauna, and historical monuments.', '100', '0', 'Tiergarten', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Berlin TV Tower', 'A striking television tower offering panoramic views of the city.', '200', '15', 'Potsdamer Platz 1', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Charlottenburg Palace', 'A magnificent Baroque palace and gardens, once the residence of Prussian royalty.', '300', '10', 'Spandauer Damm 10-22', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Pergamon Museum', 'A world-renowned museum housing ancient artifacts from Greece, Rome, and the Middle East.', '200', '15', 'Bodestraße 1-2', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Humboldt Forum', 'A cultural complex dedicated to world cultures, history, and art.', '250', '10', 'Unter den Linden 2', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Berlin Zoo', 'One of the oldest zoos in the world, home to a diverse range of animals.', '250', '15', 'Hahnstraße 13', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Viktoriapark', 'A picturesque hilltop park offering stunning views of the city.', '200', '0', 'Kreuzbergstraße 70', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Hackescher Markt', 'A vibrant district with historic courtyards, shops, and restaurants.', '200', '10', 'Rosenthaler Straße 40-41', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Bebelplatz', 'A historic square associated with the Nazi book burning of 1933.', '25', '0', 'Bebelplatz', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Gedenkstätte Berliner Mauer', 'A memorial site commemorating the victims of the Berlin Wall.', '100', '0', 'Bernauer Straße 111', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Topographie des Terrors', 'A historical museum dedicated to the history of Nazi terror.', '150', '0', 'Niederkirchnerstraße 8', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Charlottenburg Palace Park', 'Expansive baroque gardens surrounding the historic Prussian royal residence.', '150', '0', 'Spandauer Damm 10-22', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Tempelhofer Feld', 'A vast former airport field now serving as a popular public park for recreation.', '300', '0', 'Tempelhofer Damm', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Gendarmenmarkt', 'One of Berlins most beautiful squares, framed by the Konzerthaus and two symmetrical cathedrals.', '75', '0', 'Gendarmenmarkt', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Kaiser Wilhelm Memorial Church', 'A striking landmark featuring a ruined tower preserved as a memorial beside a modern church.', '50', '0', 'Breitscheidplatz', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Mauerpark', 'A vibrant public park famous for its lively Sunday open-air karaoke and flea market.', '200', '0', 'Bernauer Straße 63-64', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Botanical Garden Berlin', 'One of the largest and most diverse botanical gardens in the world with historic greenhouses.', '250', '10', 'Königin-Luise-Straße 6-8', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('East Side Mall', 'A modern shopping center located right next to the East Side Gallery.', '150', '0', 'Tamara-Danz-Straße 11', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Jüdisches Museum Berlin', 'A striking architectural masterpiece exploring two millennia of German-Jewish history.', '200', '10', 'Lindenstraße 9-14', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('AquaDom & SEA LIFE Berlin', 'An immersive underwater experience featuring a massive cylindrical aquarium and diverse marine life.', '200', '18', 'Spandauer Straße 3', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Gleisdreieck Park', 'A contemporary urban park built on former railway yards, featuring green spaces and sports areas.', '150', '0', 'Möckernstraße 26', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Potsdamer Platz', 'A bustling square and business hub known for its striking modern architecture and entertainment venues.', '250', '0', 'Potsdamer Platz', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Palace of Tears', 'A former border crossing terminal at Friedrichstraße station documenting the division of Germany.', '100', '0', 'Reichstagufer 17', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Treptower Park', 'A sprawling park along the Spree River housing the monumental Soviet War Memorial.', '200', '0', 'Puschkinallee', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('German Technology Museum', 'A vast museum celebrating industrial history with historic trains, ships, and aircraft exhibits.', '300', '12', 'Trebbiner Straße 9', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Nikolaiviertel', 'Berlins oldest residential quarter, carefully restored with historic alleyways and cozy restaurants.', '75', '0', 'Nikolaikirchplatz', 'historical')")


cursor.execute("SELECT * FROM berlin")
ber_sites = cursor.fetchall()
berlin_sites = []
conn.close()



'''Krakow Sites Database'''
conn_kra = sqlite3.connect('krakow.db')
cursor_kra = conn_kra.cursor()

# Create a table
cursor_kra.execute('''
CREATE TABLE IF NOT EXISTS krakow (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_kra.commit()

#insert name, desc, time, ccost, address, category
cursor_kra.execute("INSERT INTO krakow VALUES ('Main Market Square', 'The heart of the Old Town, surrounded by colorful buildings and historic churches.', '300', '5', 'Rynek Główny 1', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Wawel Castle', 'A majestic royal castle complex overlooking the Vistula River.', '300', '10', 'Wawel 5', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('St. Marys Basilica', 'A Gothic church famous for its distinctive trumpet call.', '200', '5', 'Rynek Główny 1', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Kazimierz District', 'The former Jewish quarter, now a vibrant cultural hub.', '200', '0', 'ul. Miodowa 22', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Planty Park', 'A green belt encircling the Old Town, perfect for leisurely walks.', '200', '0', 'ul. Planty', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Kraków Barbican', 'A fortified gateway to the Old Town.', '100', '0', 'ul. Basztowa 1', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Wieliczka Salt Mine', 'A UNESCO World Heritage Site, a vast network of underground salt chambers.', '300', '0', 'ul. Daniłowicza 20', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Rynek Główny Underground Museum', 'A fascinating museum showcasing the history of the Main Market Square.', '200', '0', 'Rynek Główny 1', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Czartoryski Museum', 'A museum housing a diverse collection of art and historical artifacts.', '200', '0', 'ul. św. Jana 19', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Collegium Maius', 'The oldest building of the Jagiellonian University.', '150', '0', 'ul. Gołębia 24', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('National Museum in Krakow', 'A comprehensive museum with a vast collection of art and artifacts.', '250', '0', 'ul. św. Jana 22', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Kraków Zoological Garden', 'A zoo with a diverse range of animals, including many endangered species.', '200', '0', 'ul. Krasińskiego 9a', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Kopiec Kościuszki', 'A hilltop mound commemorating Tadeusz Kościuszko, a Polish military leader.', '50', '0', 'ul. Kościuszki 1', 'nature')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Błonia Park', 'A large park used for various events and festivals.', '150', '0', 'Błonia', 'nature')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Kraków Philharmonic Hall', 'A beautiful concert hall hosting classical music performances.', '150', '0', 'ul. Zwierzyniecka 1', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('St. Florians Gate', 'A historic gate leading to the Old Town.', '50', '0', 'ul. Floriańska 41', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Kraków Main Railway Station', 'A beautiful Art Nouveau railway station.', '75', '0', 'pl. Jana Nowaka-Jeziorańskiego 1', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Smoczy Smok Wawelski', 'A mythical dragon sculpture near Wawel Castle.', '50', '0', 'ul. Wawel 5', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Auschwitz-Birkenau Memorial', 'The Auschwitz-Birkenau Memorial and Museum serves as a poignant reminder of the Holocaust.', '300', '0', 'Auschwitz, 32-600 Oświęcim, Poland', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Manggha Museum', 'A striking contemporary center for Japanese art and culture along the Vistula River.', '200', '15', 'M. Konopnickiej 26', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Nowa Huta', 'A fascinating socialist realist planned industrial district with unique architecture.', '400', '0', 'Nowa Huta', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Rynek Podgórski', 'A picturesque square in the Podgórze district featuring the stunning St. Josephs Church.', '150', '0', 'Rynek Podgórski', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('St. Josephs Church', 'A breathtaking neo-Gothic church with a soaring tower dominating the Podgórze skyline.', '100', '0', 'Zamoyskiego 2', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Eagles Pharmacy', 'A historic WWII pharmacy inside the former ghetto operated by Tadeusz Pankiewicz.', '75', '10', 'plac Bohaterów Getta 18', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Ghetto Heroes Square', 'A poignant memorial square featuring empty bronze chairs symbolizing the deported residents.', '150', '0', 'plac Bohaterów Getta', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Tyniec Abbey', 'A historic Benedictine monastery perched dramatically on a limestone cliff above the Vistula River.', '300', '12', 'Benedyktyńska 37', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Wolski Forest', 'A vast forest area offering tranquil hiking trails, viewpoints, and nature paths.', '500', '0', 'Las Wolski', 'nature')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Plaszow Memorial Site', 'The solemn grounds of the former Nazi forced labor camp with informational markers.', '350', '0', 'Jerozolimska', 'historical')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Krakus Mound', 'An ancient prehistoric megalithic mound offering panoramic sunset views over Krakow.', '100', '0', 'Krzemionki', 'nature')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Stanislaw Wyspianski Museum', 'A dedicated art museum celebrating the works of the prominent Polish artist and playwright.', '150', '10', 'pl. Sikorskiego 6', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Botanical Garden Jagiellonian University', 'The oldest botanical garden in Poland featuring diverse plant collections and greenhouse pavilions.', '200', '8', 'Kopernika 27', 'nature')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Zakrzówek Quarry', 'A gorgeous reclaimed limestone quarry featuring a turquoise lake and scenic surrounding walking trails.', '250', '0', 'Wyzwolenia', 'nature')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Father Bernatek Footbridge', 'A pedestrian and bicycle bridge over the Vistula River adorned with balancing acrobatic sculptures.', '100', '0', 'Most Bernatka', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Jordan Park', 'A family-friendly park near the Vistula river featuring sports fields, a playground, and statues.', '200', '0', 'Al. 3 Maja 11', 'family')")
cursor_kra.execute("INSERT INTO krakow VALUES ('Aviation Museum', 'An expansive museum dedicated to aviation history, showcasing vintage aircraft and helicopters.', '300', '18', 'al. Jana Pawła II 39', 'family')")



cursor_kra.execute("SELECT * FROM krakow")
kra_sites = cursor_kra.fetchall()
krakow_sites = []
conn_kra.close()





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








'''Venice Sites Database'''
conn_ven = sqlite3.connect('venice.db')
cursor_ven = conn_ven.cursor()

# Create a table
cursor_ven.execute('''
CREATE TABLE IF NOT EXISTS venice (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_ven.commit()

#insert name, desc, time, ccost, address, category
cursor_ven.execute("INSERT INTO venice VALUES ('Campo Santa Maria Formosa', 'A charming square with a beautiful church and lively atmosphere.', '50', '0', 'Castello, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Campo San Stefano', 'A beautiful square with four churches, offering a glimpse of Venetian history.', '75', '0', 'Castello, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Fondamenta della Misericordia', 'A picturesque street with stunning views of the Grand Canal.', '50', '0', 'Dorsoduro, Venice', 'family')")
cursor_ven.execute("INSERT INTO venice VALUES ('Scuola Grande di San Marco', 'A former charitable institution with a beautiful facade and interior.', '100', '0', 'San Marco, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Jewish Ghetto', 'A historic neighborhood with synagogues and a museum.', '125', '0', 'Cannaregio, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Arsenale', 'A historic shipyard once used to build Venetian galleys.', '100', '0', 'Castello, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Punta della Dogana', 'A contemporary art museum with stunning views of the Grand Canal.', '150', '0', 'Dorsoduro, Venice', 'family')")
cursor_ven.execute("INSERT INTO venice VALUES ('Palazzo Grassi', 'A contemporary art museum showcasing international exhibitions.', '150', '0', 'San Marco, Venice', 'family')")
cursor_ven.execute("INSERT INTO venice VALUES ('Querini Stampalia Foundation', 'A cultural institution with a library, art gallery, and historical archives.', '150', '0', 'San Marco, Venice', 'historical');")
cursor_ven.execute("INSERT INTO venice VALUES ('Peggy Guggenheim Collection', 'A museum showcasing modern and contemporary art, including works by Picasso, Pollock, and Dalí.', '150', '0', 'Dorsoduro, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Libreria Acqua Alta', 'A unique bookstore with books displayed in gondolas and bathtubs.', '50', '0', 'Dorsoduro, Venice', 'family')")
cursor_ven.execute("INSERT INTO venice VALUES ('Campo San Polo', 'The second-largest square in Venice, often hosting markets and events.', '50', '0', 'San Polo, Venice', 'family')")
cursor_ven.execute("INSERT INTO venice VALUES ('Campo Santa Margherita', 'A lively square with numerous bars, restaurants, and shops.', '125', '0', 'Dorsoduro, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Teatro La Fenice', 'A historic opera house, often hosting world-class performances.', '100', '0', 'San Marco, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('San Giorgio Maggiore', 'A Benedictine monastery with a beautiful church and stunning views of Venice.', '100', '0', 'San Giorgio Maggiore, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Basilica di Santa Maria della Salute', 'A magnificent Baroque church offering stunning views of the Grand Canal.', '75', '0', 'Dorsoduro, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Ca Rezzonico', 'A Baroque palace showcasing 18th-century Venetian life and art.', '100', '0', 'Dorsoduro, Venice', 'family')")
cursor_ven.execute("INSERT INTO venice VALUES ('Ca dOro', 'A Gothic palace with a beautiful facade and a collection of Renaissance art.', '125', '0', 'Cannaregio, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Scuola Grande di San Rocco', 'A stunning Renaissance building with a magnificent collection of Tintoretto paintings.', '125', '0', 'Campo San Rocco, Venice', 'Art Gallery')")
cursor_ven.execute("INSERT INTO venice VALUES ('Rialto Market', 'A bustling market offering fresh produce, seafood, and souvenirs.', '75', '0', 'Rialto, Venice', 'Market')")
cursor_ven.execute("INSERT INTO venice VALUES ('Torcello Island', 'A peaceful island with ancient Byzantine mosaics and a serene atmosphere.', 'Half-day', '0', 'Torcello, Venice', 'Island')")
cursor_ven.execute("INSERT INTO venice VALUES ('Burano Island', 'A colorful island known for its lace-making and vibrant houses.', '400', '0', 'Burano, Venice', 'nature')")
cursor_ven.execute("INSERT INTO venice VALUES ('Murano Glass Factory', 'Witness the centuries-old tradition of glassblowing on the island of Murano.', '125', '0', 'Murano, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Gallerie dellAccademia', 'A world-class art museum showcasing Venetian paintings from the 14th to 18th centuries.', '150', '0', 'Campo della Carità, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Bridge of Sighs', 'A romantic bridge connecting the Doges Palace to the Prigioni, offering a unique perspective of Venice.', '25', '0', 'Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Grand Canal', 'The main waterway of Venice, lined with stunning palaces and churches.', '50', '0', 'Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Rialto Bridge', 'A historic bridge spanning the Grand Canal, offering beautiful views.', '50', '0', 'Rialto, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('St. Marks Basilica', 'A stunning Byzantine cathedral with golden mosaics and intricate details.', '125', '0', 'Piazza San Marco, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Doges Palace', 'A magnificent palace overlooking St. Marks Square, once the seat of Venetian power.', '150', '0', 'Piazza San Marco, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('St. Marks Square', 'The heart of Venice, with St. Marks Basilica, Doges Palace, and Campanile.', '50', '0', 'Piazza San Marco, Venice', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Palazzo Contarini del Bovolo', 'A hidden Gothic palace famous for its magnificent multi-arched spiral staircase tower.', '100', '10', 'San Marco 4303', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Squero di San Trovaso', 'One of the very last working boatyards where traditional Venetian gondolas are built and repaired.', '75', '0', 'Dorsoduro 1097', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('San Giovanni e Paolo', 'A grand Dominican basilica housing the tombs of numerous Venetian doges and stunning art.', '150', '5', 'Campo SS. Giovanni e Paolo', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Santa Maria dei Miracoli', 'An exquisite early Renaissance church entirely covered inside and out in multicolored marble.', '75', '4', 'Cannaregio 6075', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Chiesa dei Gesuiti', 'A striking baroque church renowned for its mind-bending green-and-white inlaid marble interior.', '75', '0', 'Campo dei Gesuiti', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Palazzo Mocenigo', 'A historic palace showcasing exquisite historical textiles, costumes, and 18th-century scents.', '125', '10', 'Santa Croce 1992', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Natural History Museum of Venice', 'A fascinating museum housed in a Byzantine-style palace exploring biodiversity and natural history.', '150', '10', 'Santa Croce 1730', 'family')")
cursor_ven.execute("INSERT INTO venice VALUES ('San Zaccaria', 'A magnificent church blending Gothic and Renaissance styles, famous for its luminous Bellini altarpiece.', '100', '0', 'Campo San Zaccaria', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('San Giacomo di Rialto', 'Considered the oldest church in Venice, featuring a striking 15th-century clock on its facade.', '50', '0', 'San Polo 601', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Palazzo Grimani', 'A magnificent Renaissance mansion featuring classical sculpture collections and stunning frescoed rooms.', '150', '13', 'Castello 4858', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('San Pietro di Castello', 'The historic former cathedral of Venice, featuring a leaning brick bell tower and peaceful grounds.', '100', '0', 'Castello', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Lido di Venezia', 'A long sandy barrier island famous for its grand hotels, beaches, and the annual film festival.', '300', '0', 'Lido di Venezia', 'nature')")
cursor_ven.execute("INSERT INTO venice VALUES ('SantErasmo', 'The agricultural island known as the vegetable garden of Venice, offering quiet bike paths and fields.', '300', '0', 'SantErasmo', 'nature')")
cursor_ven.execute("INSERT INTO venice VALUES ('San Francesco della Vigna', 'A serene Franciscan monastic complex featuring peaceful cloisters and Renaissance art masterpieces.', '100', '0', 'Castello 2786', 'historical')")
cursor_ven.execute("INSERT INTO venice VALUES ('Ca Corner della Regina', 'A majestic baroque palace on the Grand Canal hosting contemporary art exhibitions.', '100', '10', 'Santa Croce 2215', 'historical')")




cursor_ven.execute("SELECT * FROM venice")
ven_sites = cursor_ven.fetchall()
venice_sites = []
conn_ven.close()



'''Munich Sites Database'''
conn_mun = sqlite3.connect('munich.db')
cursor_mun = conn_mun.cursor()

# Create a table
cursor_mun.execute('''
CREATE TABLE IF NOT EXISTS munich (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_mun.commit()

#insert name, desc, time, ccost, address, category
cursor_mun.execute("INSERT INTO munich VALUES ('Marienplatz', 'The vibrant central square of Munich featuring the Glockenspiel and New Town Hall.', '400', '0', 'Marienplatz 1', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Nymphenburg Palace', 'A magnificent baroque palace featuring expansive royal gardens and pavilions.', '300', '10', 'Schloss Nymphenburg 1', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Englischer Garten', 'One of the worlds largest urban public parks featuring a famous river wave for surfing.', '500', '0', 'Englischer Garten', 'nature')")
cursor_mun.execute("INSERT INTO munich VALUES ('Munich Residenz', 'The former royal palace of the Bavarian monarchs showcasing lavish rooms and crown jewels.', '250', '9', 'Residenzstraße 1', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Deutsches Museum', 'One of the worlds largest museums of science and technology, spanning multiple floors of exhibits.', '400', '15', 'Museumsinsel 1', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('BMW Museum', 'A museum showcasing the history and innovative designs of BMW automobiles and motorcycles.', '200', '10', 'Am Olympiapark 2', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('Olympiapark', 'A sprawling park built for the 1972 Summer Olympics featuring iconic tent-like architecture.', '350', '0', 'Spiridon-Louis-Ring 21', 'nature')")
cursor_mun.execute("INSERT INTO munich VALUES ('Frauenkirche', 'The iconic cathedral of Munich known for its twin onion-domed towers.', '150', '0', 'Frauenplatz 12', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Viktualienmarkt', 'A bustling daily outdoor food market offering regional delicacies, flowers, and fresh produce.', '300', '0', 'Viktualienmarkt 3', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Asam Church', 'An exquisite late-baroque church adorned with breathtaking stucco work, frescoes, and gold leaf.', '75', '0', 'Sendlinger Str. 32', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Alte Pinakothek', 'One of the oldest art galleries in the world housing an extensive collection of European old master paintings.', '200', '7', 'Barer Str. 27', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Hofbräuhaus München', 'The world-famous historic beer hall established in 1589, offering traditional Bavarian food and music.', '350', '0', 'Platzl 9', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Tierpark Hellabrunn', 'A scenic geo-zoo nestled along the Isar River, showcasing animals grouped by geographical continents.', '300', '18', 'Administrator-Schwaiger-Weg 4', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('Allianz Arena', 'The futuristic football stadium famous for its glowing exterior shell that changes colors.', '250', '19', 'Werner-Heisenberg-Allee 25', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('Odeonsplatz', 'A grand square in Munich designed in the Italian style, featuring the Feldherrnhalle monument.', '150', '0', 'Odeonsplatz', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Theatinerkirche', 'A striking yellow baroque church featuring an Italian-inspired facade and soaring dome.', '100', '0', 'Salvatoreplatz V', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('BMW Welt', 'A futuristic exhibition and delivery center showcasing cutting-edge BMW vehicles and technology.', '300', '0', 'Am Olympiapark 1', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('Olympiaturm', 'A soaring telecommunications tower featuring an observation deck with panoramic views of the city and Alps.', '150', '11', 'Spiridon-Louis-Ring 7', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('Nymphenburg Palace Park', 'Expansive landscaped parkland surrounding Nymphenburg Palace with scenic canals and pavilions.', '250', '0', 'Schloss Nymphenburg', 'nature')")
cursor_mun.execute("INSERT INTO munich VALUES ('Dachau Concentration Camp Memorial', 'A solemn and historically significant memorial site detailing the horrors of the Nazi regime.', '200', '0', 'Dachauer Str. 35', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Nymphenburg Palace', 'Baroque summer residence of the Wittelsbach rulers with grand halls, pavilions, and park grounds', '85', '12', 'Schloss Nymphenburg 1, 80638 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Munich Residenz', 'Vast former royal palace complex of Bavarian monarchs featuring staterooms, courtyards, and court church', '85', '15', 'Residenzstrasse 1, 80333 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Frauenkirche', 'Late Gothic brick cathedral and Munich skyline landmark topped by twin domed towers', '65', '0', 'Frauenplatz 12, 80331 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('St. Peter Church (Alter Peter)', 'Munichs oldest parish church with baroque interiors and a tower offering views over the Old Town', '65', '5', 'Rindermarkt 1, 80331 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Asamkirche', 'Compact ornate baroque church built by the Asam brothers with rich stucco, gilding, and frescoes', '60', '0', 'Sendlinger Strasse 32, 80331 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Theatinerkirche', 'High baroque church on Odeonsplatz with a tall dome, cream facade, and royal burial vault', '65', '0', 'Theatinerstrasse 22, 80333 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Altes Rathaus (Old Town Hall)', 'Medieval civic hall on Marienplatz rebuilt in Gothic style with a tower and historic assembly hall', '60', '6', 'Marienplatz 15, 80331 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Feldherrnhalle', 'Monumental loggia on Odeonsplatz modeled after Florence Loggia dei Lanzi honoring Bavarian military history', '60', '0', 'Odeonsplatz, 80539 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Siegestor', 'Triumphal arch in Schwabing built in the mid-nineteenth century and now dedicated to peace', '60', '0', 'Geschwister-Scholl-Platz, 80539 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Bavarian National Museum', 'Extensive museum chronicling Bavarian cultural, decorative, and sculptural history from medieval to modern times', '80', '7', 'Prinzregentenstrasse 3, 80538 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Hofbrauhaus am Platzl', 'Historic beer hall founded in 1589 with vaulted halls, traditional music, and Bavarian fare', '70', '0', 'Platzl 9, 80331 Munchen, Germany', 'historical')")
cursor_mun.execute("INSERT INTO munich VALUES ('Deutsches Museum', 'Large science and technology museum with interactive exhibits on flight, energy, engineering, and inventions', '90', '16', 'Museumsinsel 1, 80538 Munchen, Germany', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('BMW Welt and BMW Museum', 'Automotive exhibition hub and museum in Milbertshofen showcasing car design, engineering, and concept models', '75', '12', 'Am Olympiapark 1, 80809 Munchen, Germany', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('Viktualienmarkt', 'Open-air food market near Marienplatz with stalls for produce, cheeses, sausages, snacks, and beer garden seating', '65', '0', 'Viktualienmarkt 3, 80331 Munchen, Germany', 'family')")
cursor_mun.execute("INSERT INTO munich VALUES ('Englischer Garten', 'Sprawling urban park along the Isar featuring meadows, walking trails, a Japanese teahouse, and river waves', '80', '0', 'Englischer Garten, 80538 Munchen, Germany', 'nature')")
cursor_mun.execute("INSERT INTO munich VALUES ('Hofgarten', 'Formal renaissance garden beside the Munich Residenz with gravel paths, arcades, and the central Diana Temple', '60', '0', 'Hofgartenstrasse, 80538 Munchen, Germany', 'nature')")



cursor_mun.execute("SELECT * FROM munich")
mun_sites = cursor_mun.fetchall()
munich_sites = []
conn_mun.close()




'''Paris Sites Database'''
conn_par = sqlite3.connect('paris.db')
cursor_par = conn_par.cursor()

# Create a table
cursor_par.execute('''
CREATE TABLE IF NOT EXISTS krakow (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_par.commit()

#insert name, desc, time, ccost, address, category
cursor_par.execute("INSERT INTO paris VALUES ('Eiffel Tower', 'The iconic iron lattice tower on the Champ de Mars, offering breathtaking views of Paris.', '500', '25', 'Champ de Mars', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Louvre Museum', 'The worlds largest art museum and historic monument, housing the Mona Lisa.', '600', '22', 'Rue de Rivoli', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Notre-Dame Cathedral', 'A medieval Catholic cathedral on the Île de la Cité renowned for French Gothic architecture.', '400', '0', '6 Parvis Notre-Dame', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Sacré-Cœur Basilica', 'A striking Roman Catholic church atop the highest point in the city, offering panoramic views.', '350', '0', '35 Rue du Chevalier de la Barre', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Palace of Versailles', 'The opulent former royal residence of French kings featuring the Hall of Mirrors and grand gardens.', '500', '21', 'Place dArmes, Versailles', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Musée dOrsay', 'A world-renowned museum housed in a former Beaux-Arts railway station, featuring Impressionist masterpieces.', '400', '16', '1 Rue de la Légion dHonneur', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Arc de Triomphe', 'A monumental triumphal arch honoring those who fought for France, with an observation deck.', '300', '13', 'Pl. Charles de Gaulle', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Luxembourg Gardens', 'A sprawling historic public park featuring tree-lined promenades, fountains, and puppet theaters.', '350', '0', 'Rue de Vaugirard', 'nature')")
cursor_par.execute("INSERT INTO paris VALUES ('Sainte-Chapelle', 'A royal chapel famous for its stunning 13th-century stained glass windows.', '200', '12', '8 Boulevard du Palais', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Pantheon', 'A grand neoclassical mausoleum in the Latin Quarter containing the remains of distinguished French citizens.', '150', '11', 'Pl. du Panthéon', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Catacombs of Paris', 'An underground ossuary holding the remains of millions of people in a network of former limestone quarries.', '250', '29', '1 Avenue du Colonel Henri Rol-Tanguy', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Montmartre', 'A charming hilltop artistic village known for its winding cobbled streets and bohemian history.', '300', '0', 'Montmartre', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Seine River Cruises', 'A scenic boat tour offering unique perspectives of Paris iconic bridges and waterfront architecture.', '400', '15', 'Port de la Bourdonnais', 'family')")
cursor_par.execute("INSERT INTO paris VALUES ('Tuileries Garden', 'A public garden created by Catherine de Medici situated between the Louvre and Place de la Concorde.', '300', '0', 'Pl. de la Concorde', 'nature')")
cursor_par.execute("INSERT INTO paris VALUES ('Centre Pompidou', 'A vibrant cultural institution featuring striking high-tech architecture and modern art collections.', '250', '15', 'Pl. Georges-Pompidou', 'family')")
cursor_par.execute("INSERT INTO paris VALUES ('Pére Lachaise Cemetery', 'The largest cemetery in Paris, famous as the final resting place of many legendary artists and writers.', '200', '0', '16 Rue du Repos', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Latin Quarter', 'A historic student district known for its lively atmosphere, bookstores, and traditional bistros.', '300', '0', 'Latin Quarter', 'family')")
cursor_par.execute("INSERT INTO paris VALUES ('Canal Saint-Martin', 'A trendy picturesque canal lined with tree-shaded banks, iron footbridges, and cozy cafes.', '200', '0', 'Canal Saint-Martin', 'nature')")
cursor_par.execute("INSERT INTO paris VALUES ('Rodin Museum', 'A museum showcasing the sculptures and works of Auguste Rodin in an elegant mansion and garden.', '150', '14', '77 Rue de Varenne', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Saint-Ouen Flea Market', 'One of the worlds largest antique and vintage markets, brimming with unique treasures.', '150', '0', '140 Rue des Rosiers', 'family')")
cursor_par.execute("INSERT INTO paris VALUES ('Conciergerie', 'A historic former royal palace and prison where Marie Antoinette was imprisoned during the French Revolution.', '150', '13', '2 Boulevard du Palais', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Musée de l Orangerie', 'An art gallery showcasing Claude Monets massive Water Lilies murals in custom oval rooms.', '150', '14', 'Jardin Tuileries', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Les Invalides', 'A monumental complex containing military museums and the tomb of Napoleon Bonaparte.', '300', '15', '129 Rue de Grenelle', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Place des Vosges', 'The oldest planned square in Paris, surrounded by red-brick vaulted arcades and historic mansions.', '150', '0', 'Place des Vosges', 'nature')")
cursor_par.execute("INSERT INTO paris VALUES ('Le Marais', 'A historic district known for its medieval architecture, vibrant boutiques, and Jewish heritage.', '300', '0', 'Le Marais', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Champs-Élysées', 'World-famous avenue lined with theaters, cafes, luxury shops, and plane trees.', '200', '0', 'Avenue des Champs-Élysées', 'family')")
cursor_par.execute("INSERT INTO paris VALUES ('Palais Garnier', 'A lavish 19th-century opera house famous for its grand staircase and Chagall ceiling.', '200', '15', 'Pl. de l Opéra', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Musée Picasso Paris', 'A museum housing the worlds largest collection of works by Pablo Picasso in a historic mansion.', '200', '16', '5 Rue de Thorigny', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Montparnasse Tower', 'A soaring skyscraper offering a panoramic open-air observation deck with incredible views of the Eiffel Tower.', '150', '23', '33 Avenue du Maine', 'family')")
cursor_par.execute("INSERT INTO paris VALUES ('Parc de Belleville', 'A hillside park offering panoramic views of the city skyline, vineyards, and modern art sculptures.', '150', '0', '47 Rue des Couronnes', 'nature')")
cursor_par.execute("INSERT INTO paris VALUES ('Grand Palais', 'A magnificent historic glass-roofed exhibition hall built for the 1900 Universal Exposition.', '150', '16', '3 Avenue du Général Eisenhower', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Petit Palais', 'An ornate beaux-arts palace housing the City of Paris Fine Arts Museum with free permanent collections.', '150', '0', 'Avenue Winston Churchill', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Parc des Buttes-Chaumont', 'A dramatic romantic public park featuring steep cliffs, suspension bridges, and a hilltop temple.', '250', '0', '1 Rue Botzaris', 'nature')")
cursor_par.execute("INSERT INTO paris VALUES ('Château de Vincennes', 'A massive medieval royal fortress featuring Europes tallest keep and a historic chapel.', '200', '13', 'Avenue de Paris, Vincennes', 'historical')")
cursor_par.execute("INSERT INTO paris VALUES ('Musée Marmottan Monet', 'A museum housing a premier collection of Claude Monet works including Impression, Sunrise.', '150', '14', '2 Rue Louis Boilly', 'historical')")




cursor_par.execute("SELECT * FROM paris")
par_sites = cursor_par.fetchall()
paris_sites = []
conn_par.close()


'''London Sites Database'''
conn_lon = sqlite3.connect('london.db')
cursor_lon = conn_lon.cursor()

# Create a table
cursor_lon.execute('''
CREATE TABLE IF NOT EXISTS london (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_lon.commit()

cursor_lon.execute("INSERT INTO london VALUES ('Tower of London', 'A historic castle housing the Crown Jewels and centuries of royal history', '85', '38', 'London EC3N 4AB', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('British Museum', 'A world-famous museum dedicated to human history, art, and culture', '90', '0', 'Great Russell St, London WC1B 3DG', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Banqueting House', 'Classical Palladian hall designed by Inigo Jones with Rubens ceiling paintings on Whitehall', '60', '18', 'Whitehall, London SW1A 2ER', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Buckingham Palace', 'The official London residence and administrative headquarters of the British monarch', '70', '30', 'Westminster, London SW1A 1AA', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Big Ben and Houses of Parliament', 'The iconic clock tower and seat of British parliamentary democracy', '65', '25', 'Westminster, London SW1A 0AA', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('St Pauls Cathedral', 'An iconic cathedral featuring Sir Christopher Wrens magnificent dome', '75', '27', 'St. Pauls Churchyard, London EC4M 8AD', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Westminster Abbey', 'A Gothic abbey church used for coronations and royal weddings', '75', '32', '20 Deans Yd, London SW1P 3PA', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Tower Bridge', 'A historic Victorian combined bascule and suspension bridge across the Thames', '60', '13', 'Tower Bridge Rd, London SE1 2UP', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('National Gallery', 'An art museum housing a collection of over 2,300 paintings in Trafalgar Square', '80', '0', 'Trafalgar Square, London WC2N 5DN', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Lincolns Inn', 'Historic Inn of Court with Tudor brick gatehouse, ancient gardens, and legal heritage', '65', '0', 'Lincolns Inn, London WC2A 3TL', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Natural History Museum', 'A museum showcasing vast exhibits of natural history and dinosaur skeletons', '85', '0', 'Cromwell Rd, London SW7 5BD', 'family')")
cursor_lon.execute("INSERT INTO london VALUES ('Science Museum', 'An interactive museum celebrating world-changing scientific achievements', '80', '0', 'Exhibition Rd, London SW7 2DD', 'family')")
cursor_lon.execute("INSERT INTO london VALUES ('Victoria and Albert Museum', 'The worlds leading museum of art, design, and performance', '85', '0', 'Cromwell Rd, London SW7 2RL', 'family')")
cursor_lon.execute("INSERT INTO london VALUES ('Hyde Park', 'One of the largest and most famous royal parks in central London', '70', '0', 'London, UK', 'nature')")
cursor_lon.execute("INSERT INTO london VALUES ('Regents Park', 'A scenic royal park featuring beautiful rose gardens and London Zoo', '70', '0', 'London, UK', 'nature')")
cursor_lon.execute("INSERT INTO london VALUES ('Old Royal Naval College', 'Grand riverside complex designed by Christopher Wren with the Painted Hall in Greenwich', '75', '15', 'King William Walk, London SE10 9NN', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Somerset House', 'Neoclassical riverside courtyard complex built on a former Tudor palace site', '70', '0', 'Strand, London WC2R 1LA', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Temple Church', 'Twelfth-century round church built by the Knights Templar between Fleet Street and the Thames', '60', '5', 'Temple, London EC4Y 7BB', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Kensington Palace', 'A royal residence set within Kensington Gardens', '70', '20', 'Kensington Gardens, London W8 4PX', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Hampton Court Palace', 'The historic Tudor palace of King Henry VIII with famous maze gardens', '90', '32', 'East Molesey KT8 9AU', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Greenwich Park', 'Historic park offering sweeping views across the Thames and the Royal Observatory', '75', '0', 'London SE10 8QY', 'nature')")
cursor_lon.execute("INSERT INTO london VALUES ('Royal Observatory Greenwich', 'Home of Greenwich Mean Time and the Prime Meridian line', '70', '22', 'Blackheath Ave, London SE10 8XJ', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Tate Britain', 'An art gallery housing the national collection of British art from 1500 to the present', '75', '0', 'Millbank, London SW1P 4RG', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Shakespeare Globe', 'A faithful reconstruction of Shakespeares open-air Elizabethan theatre', '70', '25', '21 New Globe Walk, London SE1 9DT', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Sky Garden', 'A lush public garden spread across three stories with 360-degree views', '60', '0', '1 Sky Garden Walk, London EC3M 8AF', 'family')")
cursor_lon.execute("INSERT INTO london VALUES ('Madame Tussauds London', 'The world-famous wax museum featuring hyper-realistic celebrity figures', '75', '39', 'Marylebone Rd, London NW1 5LR', 'family')")
cursor_lon.execute("INSERT INTO london VALUES ('Churchill War Rooms', 'The subterranean underground bunker used by Winston Churchill during WWII', '75', '30', 'Clarence St, London SW1A 2AQ', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Imperial War Museum', 'A powerful museum illustrating conflicts from World War I to the present day', '80', '0', 'Lambeth Rd, London SE1 6HZ', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Piccadilly Circus', 'A bustling hub known for its dazzling neon billboards and iconic fountain', '60', '0', 'London W1J 7SE', 'family')")
cursor_lon.execute("INSERT INTO london VALUES ('Trafalgar Square', 'A public square dominated by Nelsons Column and guardian lions', '60', '0', 'Trafalgar Sq, London WC2N 5DS', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('St James Park', 'The oldest royal park, featuring a lake filled with pelicans and views of Buckingham Palace', '65', '0', 'London SW1A 2BJ', 'nature')")
cursor_lon.execute("INSERT INTO london VALUES ('Portobello Road Market', 'A famous street market known for antiques, fashion, and colorful houses', '70', '0', 'Portobello Rd, London W11 1LA', 'nature')")

cursor_lon.execute("SELECT * FROM london")
lon_sites = cursor_lon.fetchall()
london_sites = []
conn_lon.close()


'''Rome Sites Database'''
conn_rom = sqlite3.connect('rome.db')
cursor_rom = conn_rom.cursor()

# Create a table
cursor_rom.execute('''
CREATE TABLE IF NOT EXISTS rome (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_rom.commit()

cursor_rom.execute("INSERT INTO rome VALUES ('Colosseum', 'The iconic ancient amphitheatre where gladiators battled, considered one of the wonders of the world.', '90', '24', 'Piazza del Colosseo, 1, 00184 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Vatican Museums and Sistine Chapel', 'Vast museum complex housing priceless art collections and Michelangelos famous Sistine Chapel ceiling.', '100', '20', '00120 Vatican City', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('St Peters Basilica', 'The spiritual center of the Catholic Church and a masterpiece of Renaissance architecture.', '80', '0', 'Piazza San Pietro, 00120 Vatican City', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Trevi Fountain', 'The largest and most famous Baroque fountain in the city, where visitors toss coins for good luck.', '40', '0', 'Piazza di Trevi, 00187 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Pantheon', 'A remarkably preserved former Roman temple featuring a massive unreinforced concrete dome and oculus.', '60', '5', 'Piazza della Rotonda, 00186 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Roman Forum', 'The rectangular plaza surrounded by the ruins of several important ancient government buildings.', '80', '18', 'Via della Salara Vecchia, 5/6, 00186 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Palatine Hill', 'The centremost of the Seven Hills of Rome and one of the most ancient parts of the city.', '70', '18', '00186 Rome, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Piazza Navona', 'A lively historic square featuring stunning Baroque fountains like Berninis Fountain of the Four Rivers.', '50', '0', 'Piazza Navona, 00186 Roma RM, Italy', 'family')")
cursor_rom.execute("INSERT INTO rome VALUES ('Spanish Steps', 'A monumental 135-step stairway connecting the Piazza di Spagna below with the Trinita dei Monti church above.', '45', '0', 'Piazza di Spagna, 00187 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Castel Sant Angelo', 'A towering cylindrical building originally commissioned by Hadrian as a mausoleum, later used by popes.', '75', '16', 'Lungotevere Castello, 50, 00193 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Borghese Gallery and Gardens', 'An art gallery housed in a former villa containing a substantial part of the Borghese collection of paintings and sculptures.', '85', '15', 'Piazzale Scipione Borghese, 5, 00197 Roma RM, Italy', 'nature')")
cursor_rom.execute("INSERT INTO rome VALUES ('Altare della Patria', 'An imposing national monument built in honour of Victor Emmanuel II, the first king of a unified Italy.', '60', '0', 'Piazza Venezia, 00187 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Campo de Fiori', 'A rectangular square operating as a vibrant marketplace by day and a lively nightlife hub by evening.', '50', '0', 'Piazza Campo de Fiori, 00186 Roma RM, Italy', 'family')")
cursor_rom.execute("INSERT INTO rome VALUES ('Trastevere', 'A charming, bohemian neighborhood known for its narrow cobbled streets, traditional trattorias, and lively atmosphere.', '80', '0', 'Trastevere, 00153 Rome, Italy', 'family')")
cursor_rom.execute("INSERT INTO rome VALUES ('Capitoline Museums', 'A collection of art and archaeological museums housed in palazzi atop the Capitoline Hill.', '75', '15', 'Piazza del Campidoglio, 1, 00186 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Baths of Caracalla', 'The impressive ruins of Romes second largest ancient public Roman bath complex.', '70', '10', 'Viale delle Terme di Caracalla, 00153 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Circus Maximus', 'The ancient Roman chariot racing stadium and mass entertainment venue.', '45', '0', 'Via del Circo Massimo, 00186 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Villa Farnesina', 'A Renaissance suburban villa featuring magnificent frescoes by Raphael and other master artists.', '60', '10', 'Via della Lungara, 230, 00165 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Piazza del Popolo', 'A large neoclassical urban square featuring an Egyptian obelisk and twin churches.', '50', '0', 'Piazza del Popolo, 00187 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Arch of Constantine', 'A triumphal arch erected to commemorate Constantine Is victory over Maxentius.', '30', '0', 'Via di San Gregorio, 00186 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Trajans Market', 'A large complex of ruins considered by many to be the worlds oldest cascading shopping mall.', '60', '15', 'Via IV Novembre, 94, 00187 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Boca della Verita', 'The famous marble mask mouth of truth located in the portico of the church of Santa Maria in Cosmedin.', '30', '2', 'Piazza della Bocca della Verita, 18, 00186 Roma RM, Italy', 'family')")
cursor_rom.execute("INSERT INTO rome VALUES ('Ara Pacis Museum', 'A modern museum enclosing the Altar of Peace of Augustus, designed by architect Richard Meier.', '65', '13', 'Lungotevere in Augusta, 00186 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Basilica of San Clemente', 'A fascinating multi-layered Roman Catholic basilica spanning three distinct historical tiers.', '70', '10', 'Via Labicana, 95, 00184 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Santa Maria Maggiore', 'A major papal basilica notable for its magnificent fifth-century gold-leaf mosaics.', '60', '0', 'Piazza di Santa Maria Maggiore, 00100 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Catacombs of San Callisto', 'One of the most important and extensive early Christian underground burial sites in Rome.', '70', '12', 'Via Appia Antica, 110/126, 00179 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Appian Way Regional Park', 'A protected green area preserving one of the most strategically important ancient Roman roads.', '90', '0', 'Via Appia Antica, 42, 00179 Roma RM, Italy', 'nature')")
cursor_rom.execute("INSERT INTO rome VALUES ('Palazzo Barberini', 'A grand 17th-century Baroque palace housing the National Gallery of Ancient Art.', '75', '12', 'Via delle Quattro Fontane, 13, 00184 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Janiculum Hill', 'A scenic hill providing panoramic views across the historic center of Rome.', '50', '0', 'Piazzale Garibaldi, 00165 Roma RM, Italy', 'nature')")
cursor_rom.execute("INSERT INTO rome VALUES ('Galleria Doria Pamphilj', 'A breathtaking private art gallery inside a historic palazzo filled with masterpieces by Caravaggio and Titian.', '75', '15', 'Via del Corso, 305, 00186 Roma RM, Italy', 'historical')")
cursor_rom.execute("INSERT INTO rome VALUES ('Galleria Alberto Sordi', 'A historic Art Nouveau shopping arcade located right in the heart of Romes shopping district.', '40', '0', 'Piazza Colonna, 00187 Roma RM, Italy', 'family')")

cursor_rom.execute("SELECT * FROM rome")
rom_sites = cursor_rom.fetchall()
rome_sites = []
conn_rom.close()





'''Barcelona Sites Database'''
conn_bar = sqlite3.connect('barcelona.db')
cursor_bar = conn_bar.cursor()

# Create a table
cursor_bar.execute('''
CREATE TABLE IF NOT EXISTS barcelona (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_bar.commit()

cursor_bar.execute("INSERT INTO barcelona VALUES ('Sagrada Familia', 'Antoni Gaudis monumental unfinished basilica renowned for towering spires and stained glass', '90', '26', 'Carrer de Mallorca, 401, 08013 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Park Guell', 'Colorful hilltop park designed by Gaudi featuring mosaic benches, terraces, and city views', '80', '18', 'Carrer d Olot, s/n, 08024 Barcelona, Spain', 'nature')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Casa Batllo', 'Modernist apartment building remodeled by Gaudi with undulating facades and dragon-inspired details', '75', '35', 'Passeig de Gracia, 43, 08007 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Casa Mila (La Pedrera)', 'Gaudi stone residence famous for its wavy exterior, Espai Gaudi exhibit, and sculpted rooftop', '75', '29', 'Passeig de Gracia, 92, 08008 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Picasso Museum', 'Art museum in El Born housing over 4,000 works tracing Pablo Picassos early development', '75', '12', 'Carrer de Montcada, 15-23, 08003 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Gothic Quarter (Barri Gotic)', 'Historic maze of narrow medieval alleys, plazas, and Roman remnants in central Barcelona', '80', '0', 'Barri Gotic, 08002 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Barcelona Cathedral', 'Gothic cathedral in the Barri Gotic featuring flying buttresses, cloisters, and rooftop views', '65', '9', 'Pla de la Seu, s/n, 08002 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Santa Maria del Mar', 'Soaring 14th-century Catalan Gothic church in the Ribera and El Born district', '60', '0', 'Placa de Santa Maria, 1, 08003 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Sant Felip Neri Square', 'Quiet baroque plaza in the Gothic Quarter with a historic church and scarred stone walls from the Spanish Civil War', '60', '0', 'Placa de Sant Felip Neri, s/n, 08002 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Temple of Augustus', 'Remnants of a first-century Roman temple featuring tall Corinthian columns hidden inside a Gothic courtyard', '60', '0', 'Carrer del Paradis, 10, 08002 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Basilica of Santa Maria del Pi', 'Fourteenth-century Catalan Gothic church in the Gothic Quarter known for its large rose window and bell tower', '65', '10', 'Placa del Pi, 7, 08002 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Hospital de la Santa Creu', 'Medieval Gothic hospital complex in El Raval with tranquil courtyards and historic civic buildings', '70', '0', 'Carrer de l Hospital, 56, 08001 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Palau de la Virreina', 'Eighteenth-century Baroque palace on La Rambla built for the Viceroy of Peru and now an exhibition center', '65', '0', 'La Rambla, 99, 08002 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Casa Vicens', 'Gaudi first major house featuring vibrant ceramic tiles and Moorish-inspired motifs', '65', '20', 'Carrer de les Carolines, 20-26, 08012 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Recinte Modernista de Sant Pau', 'Art Nouveau hospital complex designed by Lluis Domenech i Montaner with garden pavilions', '75', '17', 'Carrer de Sant Antoni Maria Claret, 167, 08025 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Parc de la Ciutadella', 'Expansive city park with a boating lake, palm trees, zoo entrance, and grand fountain', '75', '0', 'Passeig de Picasso, 21, 08003 Barcelona, Spain', 'nature')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Arc de Triomf', 'Red-brick triumphal arch built as the main entrance for the 1888 Barcelona World Fair', '60', '0', 'Passeig de Lluis Companys, s/n, 08018 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('National Art Museum of Catalonia (MNAC)', 'Museum inside Palau Nacional on Montjuic showcasing Romanesque frescoes and Catalan art', '85', '12', 'Parc de Montjuic, Miramar, 08038 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Montjuic Castle', 'Hilltop military fortress overlooking the harbor and sea with panoramic views', '70', '12', 'Carretera de Montjuic, 66, 08038 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('El Born Cultural and Memorial Centre', 'Historic 1714 market hall preserving excavated archaeological ruins from the Siege of Barcelona', '70', '6', 'Placa Comercial, 12, 08003 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Mies van der Rohe Pavilion', 'Minimalist modernist pavilion built for the 1929 International Exposition using marble and glass', '60', '10', 'Av. de Francesc Ferrer i Guardia, 7, 08038 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Fundacio Joan Miro', 'Bright hilltop gallery on Montjuic dedicated to surrealist painter and sculptor Joan Miro', '75', '15', 'Parc de Montjuic, s/n, 08038 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Palau Guell', 'Early Gaudi townhouse near La Rambla with dramatic parabolic arches and rooftop chimneys', '70', '12', 'Carrer Nou de la Rambla, 3-5, 08001 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Monestir de Sant Pau del Camp', 'Small Romanesque monastery in El Raval dating to the tenth and twelfth centuries with a carved cloister', '65', '5', 'Carrer de Sant Pau, 101, 08001 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Barceloneta Beach', 'Popular urban sandy beach and waterfront promenade east of the old port', '75', '0', 'Passeig Maritim de la Barceloneta, 08003 Barcelona, Spain', 'nature')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Port Vell', 'Historic waterfront harbor featuring boardwalks, marina views, and Maremagnum shopping', '65', '0', 'Moll d Espanya, 08039 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Christopher Columbus Monument', 'Tall cast-iron column at the lower end of La Rambla marking Columbus return to Spain', '60', '8', 'Placas del Portal de la Pau, s/n, 08002 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Torre Glories', 'Bullet-shaped glass-and-steel skyscraper in Poblenou with an observation deck and light art', '65', '25', 'Av. Diagonal, 211, 08018 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Santa Caterina Market', 'Neighborhood market near the cathedral topped by a colorful undulating mosaic roof', '60', '0', 'Av. de Francesc Cambo, 16, 08003 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Sant Antoni Market', 'Restored 19th-century market hall in Sant Antoni hosting food stalls and weekend book/collectible markets', '65', '0', 'Carrer del Comte d Urgell, 1, 08011 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Barcelona History Museum (MUHBA)', 'Museum complex in the Gothic Quarter preserving subterranean Roman ruins and medieval streets', '75', '7', 'Placa del Rei, s/n, 08002 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Tibidabo Amusement Park', 'Historic hilltop amusement park at Barcelona highest peak with vintage rides and city views', '85', '35', 'Pl. del Tibidabo, 3, 4, 08035 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Pedralbes Monastery', 'Peaceful 14th-century Gothic royal monastery with three-story cloisters and stained glass', '75', '5', 'Baixada del Monestir, 9, 08034 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Casa Amatller', 'Playful Modernist house next to Casa Batllo designed by Josep Puig i Cadafalch with stepped gables', '65', '20', 'Passeig de Gracia, 41, 08007 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Casa de les Punxes', 'Castle-like Modernist corner building in Eixample topped by six conical spires', '65', '15', 'Av. Diagonal, 420, 08037 Barcelona, Spain', 'historical')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('CosmoCaixa Barcelona', 'Interactive science museum featuring a flooded Amazon forest exhibit, planetarium, and hands-on labs', '85', '8', 'Carrer d Isaac Newton, 26, 08022 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('L Aquarium Barcelona', 'Large marine aquarium at Port Vell with a walk-through shark tunnel and Mediterranean tanks', '75', '28', 'Moll d Espanya del Port Vell, s/n, 08039 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Montjuic Cable Car', 'Aerial gondola ride climbing Montjuic hill with sweeping views of the harbor, city, and sea', '60', '17', 'Av. de Miramar, 30, 08038 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Bunkers del Carmel', 'Elevated hilltop ruins and viewpoints offering 360-degree panoramas across Barcelona', '65', '0', 'Carrer de Mari Laborda, s/n, 08032 Barcelona, Spain', 'nature')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Jardins de Mossen Costa i Llobera', 'Coastal hillside botanical garden on Montjuic filled with cacti, succulents, and sea views', '65', '0', 'Ctra. de Miramar, 38, 08038 Barcelona, Spain', 'nature')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Poble Espanyol', 'Open-air architectural village on Montjuic showcasing replicas of traditional Spanish streets and crafts', '75', '16', 'Av. de Francesc Ferrer i Guardia, 13, 08038 Barcelona, Spain', 'family')")
cursor_bar.execute("INSERT INTO barcelona VALUES ('Collserola Natural Park', 'Vast forested mountain range bordering Barcelona with hiking trails, wildlife, and lookout points', '85', '0', 'Ctra. de Vallvidrera al Tibidabo, 08017 Barcelona, Spain', 'nature')")

cursor_bar.execute("SELECT * FROM barcelona")
bar_sites = cursor_bar.fetchall()
barcelona_sites = []
conn_bar.close()



'''Istanbul Sites Database'''
conn_ist = sqlite3.connect('istanbul.db')
cursor_ist = conn_ist.cursor()

# Create a table
cursor_ist.execute('''
CREATE TABLE IF NOT EXISTS istanbul (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_ist.commit()

cursor_ist.execute("INSERT INTO istanbul VALUES ('Hagia Sophia Grand Mosque', 'Monumental sixth-century domed structure blending Byzantine mosaics and Ottoman Islamic architecture', '85', '25', 'Sultanahmet, Ayasofya Meydani No:1, 34122 Fatih/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Topkapi Palace', 'Expansive Ottoman imperial residence with courtyards, harem quarters, treasury, and Bosphorus views', '90', '40', 'Cankurtaran, 34122 Fatih/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Blue Mosque (Sultan Ahmed Mosque)', 'Historic Ottoman mosque famous for six minarets, cascading domes, and blue Iznik tilework', '70', '0', 'Binbirdirek, At Meydani Cd. No:7, 34122 Fatih/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Basilica Cistern', 'Subterranean Byzantine water reservoir supported by hundreds of columns and Medusa-base pillars', '65', '20', 'Alemdar, Yerebatan Cd. 1/3, 34110 Fatih/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Grand Bazaar', 'One of the oldest and largest covered markets in the world with thousands of shops and alleys', '80', '0', 'Beyazit, Kalpakcilar Cd. No:22, 34126 Fatih/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Spice Bazaar (Egyptian Bazaar)', 'Vibrant covered market filled with spices, Turkish delight, teas, and dried fruits', '65', '0', 'Rustem Pasa, Erzak Ambari Sok. No:92, 34116 Fatih/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Galata Tower', 'Medieval stone tower in Karakoy offering 360-degree views over the Golden Horn and Bosphorus', '65', '30', 'Bereketzade, Galata Kulesi Sk., 34421 Beyoglu/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Istiklal Avenue', 'Bustling pedestrian street in Beyoglu lined with historic tram tracks, shops, cafes, and passajes', '70', '0', 'Haci Mimi, Istiklal Cd., 34435 Beyoglu/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Dolmabahce Palace', 'Opulent nineteenth-century waterfront palace combining Baroque, Rococo, and Ottoman styles', '85', '30', 'Visnezade, Dolmabahce Cd., 34357 Besiktas/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Suleymaniye Mosque', 'Grand hillside mosque complex designed by Mimar Sinan overlooking the Golden Horn', '70', '0', 'Suleymaniye, Prof. Siddik Sami Onar Cd. No:1, 34116 Fatih/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Istanbul Archaeology Museums', 'Museum complex housing ancient Near Eastern, Greek, Roman, and Ottoman artifacts and sarcophagi', '80', '15', 'Cankurtaran, Osman Hamdi Bey Yokusu Sk., 34122 Fatih/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Maiden Tower (Kiz Kulesi)', 'Historic tower on a small islet in the Bosphorus linked to legends and harbor views', '65', '20', 'Salacak, Uskudar, 34668 Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Bosphorus Strait Ferry Ride', 'Scenic boat crossing linking European and Asian shores past palaces, waterside mansions, and bridges', '75', '5', 'Eminonu Pier, 34112 Fatih/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Taksim Square', 'Central modern square in Beyoglu serving as a major transit hub, gathering spot, and monument site', '60', '0', 'Kocatepe, Taksim Meydani, 34437 Beyoglu/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Chora Mosque (Kariye)', 'Byzantine church noted for intricate fourteenth-century mosaics and frescoes depicting biblical scenes', '70', '25', 'Dervis Ali, Kariye Cami Sk. No:18, 34087 Fatih/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Fener and Balat Districts', 'Colorful historic neighborhoods on the Golden Horn known for steep streets, painted houses, and cafes', '80', '0', 'Balat, Vodina Cd., 34087 Fatih/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Gulhane Park', 'Historic tree-lined park bordering Topkapi Palace with paths, gardens, and harbor views', '65', '0', 'Cankurtaran, Kennedy Cd., 34122 Fatih/Istanbul, Turkey', 'nature')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Yildiz Park', 'Large wooded park on a hillside between Besiktas and Ortakoy with pavilions and walking trails', '75', '0', 'Yildiz, 34349 Besiktas/Istanbul, Turkey', 'nature')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Ortakoy Mosque and Square', 'Neoclassical waterfront mosque beside the Bosphorus Bridge surrounded by cafes and street snacks', '65', '0', 'Yildiz, Mecidiye Koprusu Sk. No:1, 34347 Besiktas/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Beylerbeyi Palace', 'Nineteenth-century summer residence of Ottoman sultans on the Asian shore of the Bosphorus', '75', '18', 'Beylerbeyi, Abdullahağa Cd., 34676 Uskudar/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Moda Coastal Walk and Neighborhood', 'Lively Kadikoy waterfront promenade and artsy neighborhood with bakeries, pubs, and sunset views', '75', '0', 'Caferaga, Moda Cd., 34710 Kadikoy/Istanbul, Turkey', 'nature')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Kadikoy Market (Carsisi)', 'Bustling food market on the Asian side famous for fishmongers, meze shops, bakeries, and street food', '70', '0', 'Osmanaga, Guneshli Bahce Sk., 34714 Kadikoy/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Pera Museum', 'Cultural museum in Beyoglu featuring Orientalist paintings, Anatolian weights and measures, and exhibitions', '70', '10', 'Asmalimescit, Mesrutiyet Cd. No:65, 34430 Beyoglu/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Istanbul Modern', 'Contemporary art museum on the Karakoy waterfront housed in a Renzo Piano-designed building', '80', '22', 'Kilicalipasa, Kemankes Karamustafapasa Cd. No:1/1, 34433 Beyoglu/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Rahmi M. Koc Museum', 'Industrial, transport, and communications museum along the Golden Horn with vintage vehicles and submarines', '80', '16', 'Piripasa, Haskoy Cd. No:5, 34445 Beyoglu/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Camlica Hill', 'High hill on the Asian side offering wide panoramic views across Istanbul and the Bosphorus', '65', '0', 'Kucuk Camlica, 34696 Uskudar/Istanbul, Turkey', 'nature')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Rustem Pasha Mosque', 'Sixteenth-century mosque near the Spice Bazaar celebrated for rich geometric and floral Iznik tiles', '60', '0', 'Haserhan, Hasircilar Cd. No:7, 34116 Fatih/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Rumeli Fortress (Rumelihisari)', 'Massive Ottoman fortress built along a narrow stretch of the Bosphorus with towers and ramparts', '70', '10', 'Rumelihisari, Yahya Kemal Cd. No:42, 34470 Sariyer/Istanbul, Turkey', 'historical')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Karakoy Waterfront', 'Trendy portside district near Galata Bridge known for third-wave coffee shops, galleries, and eateries', '65', '0', 'Kemankes Karamustafapasa, Karakoy, 34425 Beyoglu/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Nisantasi Shopping District', 'Upscale district featuring designer boutiques, wide avenues, art galleries, and sidewalk cafes', '70', '0', 'Tesvikiye, Abdi Ipekci Cd., 34367 Sisli/Istanbul, Turkey', 'family')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Princes Islands (Buyukada)', 'Car-free archipelago in the Sea of Marmara reached by ferry for cycling, pine woods, and historic villas', '90', '5', 'Buyukada, 34970 Adalar/Istanbul, Turkey', 'nature')")
cursor_ist.execute("INSERT INTO istanbul VALUES ('Eyup Sultan Mosque and Pierre Loti Hill', 'Historic pilgrimage mosque and hilltop cafe overlooking the Golden Horn reached by cable car', '75', '0', 'Eyup Merkez, 34050 Eyupsultan/Istanbul, Turkey', 'historical')")

cursor_ist.execute("SELECT * FROM istanbul")
ist_sites = cursor_ist.fetchall()
istanbul_sites = []
conn_ist.close()




'''Vienna Sites Database'''
conn_vie = sqlite3.connect('vienna.db')
cursor_vie = conn_vie.cursor()

# Create a table
cursor_vie.execute('''
CREATE TABLE IF NOT EXISTS vienna (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_vie.commit()

cursor_vie.execute("INSERT INTO vienna VALUES ('Schonbrunn Palace', 'Habsburg summer residence featuring baroque state rooms, landscaped gardens, and a hilltop gloriette', '90', '29', 'Schonbrunner Schlossstrasse 47, 1130 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Hofburg Palace', 'Former imperial winter palace complex housing royal apartments, museums, and the Spanish Riding School', '85', '20', 'Michaelerkuppel, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('St. Stephens Cathedral', 'Gothic cathedral in central Vienna with a patterned tile roof, catacombs, and south tower views', '65', '7', 'Stephansplatz 3, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Belvedere Palace', 'Baroque palace complex split into Upper and Lower Belvedere with formal gardens and Klimts The Kiss', '80', '18', 'Prinz Eugen-Strasse 27, 1030 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Kunsthistorisches Museum', 'Grand museum of fine arts housing Habsburg collections of Old Masters, antiquities, and decorative arts', '85', '21', 'Maria-Theresien-Platz, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Natural History Museum Vienna', 'Palatial museum opposite the art museum displaying fossils, meteorites, minerals, and prehistoric exhibits', '80', '16', 'Maria-Theresien-Platz, 1010 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Vienna State Opera (Wiener Staatsoper)', 'Renowned opera house on the Ringstrasse offering guided tours, concerts, and evening performances', '70', '15', 'Opernring 2, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Naschmarkt', 'Lively open-air market famous for produce stalls, spices, international eateries, and weekend flea market', '65', '0', 'Naschmarkt, 1060 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Prater Amusement Park', 'Historic public park and amusement grounds anchored by the giant Ferris wheel and shady avenues', '75', '15', 'Riesenradplatz 1, 1020 Vienna, Austria', 'nature')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Rathaus (Vienna City Hall)', 'Neo-Gothic civic building on Rathausplatz hosting seasonal festivals, concerts, and public events', '60', '0', 'Friedrich-Schmidt-Platz 1, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Volksgarten', 'Central park beside the Hofburg known for rose gardens, monuments, and quiet walking paths', '60', '0', 'Burgring, 1010 Vienna, Austria', 'nature')")
cursor_vie.execute("INSERT INTO vienna VALUES ('MuseumsQuartier (MQ)', 'Large cultural complex uniting contemporary art museums, studios, courtyards, and outdoor lounges', '75', '0', 'Museumsplatz 1, 1070 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Hundertwasser House', 'Colorful apartment block with uneven floors, trees, and whimsical design inspired by Friedensreich Hundertwasser', '60', '0', 'Kegelgasse 36-38, 1030 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Albertina Museum', 'Art museum inside a Habsburg palace featuring graphic arts, modern masterpieces, and imperial staterooms', '75', '20', 'Albertinaplatz 1, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Spanish Riding School', 'Historic institution preserving classical dressage with Lipizzaner stallions in the Winter Riding School', '70', '22', 'Michaelerplatz 1, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Vienna Central Cemetery (Zentralfriedhof)', 'Vast park-like cemetery featuring art nouveau monuments and graves of Beethoven, Mozart, and Strauss', '75', '0', 'Simmeringer Hauptstrasse 234, 1110 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Donauinsel (Danube Island)', 'Long river island offering cycling paths, swimming coves, green space, and waterfront recreation', '80', '0', 'Donauinsel, 1220 Vienna, Austria', 'nature')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Danube Tower (Donauturm)', 'Tall observation tower beside the Danube offering panoramic city views and a rotating cafe', '60', '18', 'Donauturmstrasse 4, 1220 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Cafe Central', 'Historic Viennese coffee house inside Palais Ferstel known for vaulted ceilings, pastries, and literary history', '60', '0', 'Herrengasse 14, 1010 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Graben and Kohlmarkt', 'Pedestrian shopping streets in the Innere Stadt lined with luxury boutiques, jewelers, and historic facades', '70', '0', 'Kohlmarkt, 1010 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Mariahilfer Strasse', 'Viennas longest shopping street connecting the center with western districts through retail and dining', '70', '0', 'Mariahilfer Strasse, 1060 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Secession Building', 'Art Nouveau exhibition hall crowned by a gilded laurel dome and home to Beethovens Frieze', '65', '12', 'Friedrichstrasse 12, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Karlsplatz and Karlskirche', 'Baroque church with twin sculpted columns and a large dome set beside a lively central square', '65', '10', 'Kreuzherrengasse 1, 1040 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Stadtpark', 'Lush city park along the Wien River featuring ponds, bridges, and the gilded Johann Strauss monument', '65', '0', 'Parkring 1, 1010 Vienna, Austria', 'nature')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Augarten', 'Viennas oldest baroque park with tree-lined avenues, porcelain manufactory, and flak towers', '70', '0', 'Obere Augartenstrasse 40, 1020 Vienna, Austria', 'nature')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Kahlenberg', 'Wooded hill on the edge of the Vienna Woods offering views over the city, Danube, and vineyards', '75', '0', 'Am Kahlenberg, 1190 Vienna, Austria', 'nature')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Bank Austria Kunstforum Wien', 'Exhibition space on the Freyung hosting rotating modern and contemporary art shows', '65', '15', 'Freyung 8, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('House of Music (Haus der Musik)', 'Interactive sound and music museum exploring acoustics, composers, and virtual conducting', '70', '17', 'Seilerstatte 30, 1010 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Imperial Treasury (Schatzkammer)', 'Collection inside the Hofburg holding Habsburg crowns, royal regalia, and ceremonial relics', '70', '16', 'Hofburg, 1010 Vienna, Austria', 'historical')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Musikverein', 'Concert hall famous worldwide for its Golden Hall acoustics and annual New Years Concert', '65', '15', 'Musikvereinsplatz 1, 1010 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Spittelberg', 'Biedermeier alleyways near MuseumsQuartier filled with independent shops, cafes, and holiday markets', '65', '0', 'Spittelberggasse, 1070 Vienna, Austria', 'family')")
cursor_vie.execute("INSERT INTO vienna VALUES ('Grinzing', 'Traditional wine village on Viennas northern edge known for Heurigen taverns and hillside vineyards', '75', '0', 'Grinzinger Strasse, 1190 Vienna, Austria', 'historical')")

cursor_vie.execute("SELECT * FROM vienna")
vie_sites = cursor_vie.fetchall()
vienna_sites = []
conn_vie.close()




'''Lisbon Sites Database'''
conn_lis = sqlite3.connect('lisbon.db')
cursor_lis = conn_lis.cursor()

# Create a table
cursor_lis.execute('''
CREATE TABLE IF NOT EXISTS lisbon (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn_lis.commit()

cursor_lis.execute("INSERT INTO lisbon VALUES ('Jeronimos Monastery', 'Sprawling Manueline monastery in Belem featuring ornate stone carvings, cloisters, and Vasco da Gamas tomb', '85', '12', 'Praca do Imperio, 1400-206 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Belem Tower', 'Sixteenth-century fortified tower on the Tagus River built during the Age of Discovery', '65', '9', 'Av. Brasilia, 1400-038 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Padrao dos Descobrimentos', 'Monumental waterfront sculpture shaped like a caravel honoring Portuguese explorers and navigators', '60', '10', 'Av. Brasilia, 1400-038 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Sao Jorge Castle', 'Hilltop Moorish castle and royal residence overlooking Alfama, old Lisbon, and the Tagus estuary', '80', '15', 'R. de Santa Cruz do Castelo, 1100-129 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Alfama District', 'Lisbons oldest neighborhood of winding alleys, azulejo facades, viewpoints, and traditional Fado houses', '80', '0', 'Alfama, 1100 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Praca do Comercio', 'Grand riverside plaza in Baixa framed by yellow arcaded buildings and the Rua Augusta Arch', '60', '0', 'Praca do Comercio, 1100-148 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Rua Augusta Arch', 'Triumphal stone arch linking Baixa Pombalina to Praca do Comercio with rooftop river views', '55', '4', 'R. Augusta 2, 1100-053 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Santa Justa Lift', 'Neo-Gothic cast-iron elevator connecting lower Baixa streets with the higher Carmo terrace', '50', '5', 'R. do Ouro, 1150-060 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Carmo Convent', 'Atmospheric medieval church ruins left roofless after the 1755 earthquake housing an archaeological museum', '65', '7', 'Largo do Carmo, 1200-092 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Rossio Square (Praca Dom Pedro IV)', 'Lively central square in Baixa known for wave-patterned pavement, fountains, and nearby cafes', '55', '0', 'Praca Dom Pedro IV, 1100-200 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Bairro Alto', 'Historic hillside quarter with narrow streets, street art, independent shops, and busy evening nightlife', '75', '0', 'Bairro Alto, 1200 Lisboa, Portugal', 'family')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Chiado', 'Elegant central district between Baixa and Bairro Alto filled with bookstores, theaters, cafes, and shops', '70', '0', 'Chiado, 1200 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Time Out Market Lisboa', 'Bustling food hall inside Mercado da Ribeira bringing together dozens of local chefs and regional stalls', '65', '0', 'Av. 24 de Julho 49, 1200-479 Lisboa, Portugal', 'family')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('National Tile Museum (Museu Nacional do Azulejo)', 'Museum in a former convent tracing five centuries of Portuguese ceramic tile art and panels', '75', '8', 'R. da Madre De Deus 4, 1900-312 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Calouste Gulbenkian Museum', 'Acclaimed art collection set within lush gardens covering antiquity, Islamic art, and European masters', '85', '12', 'Av. de Berna 45A, 1067-001 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Museum of Art, Architecture and Technology (MAAT)', 'Contemporary riverside cultural space in Belem known for its curved walkable roof and exhibitions', '70', '11', 'Av. Brasilia, 1300-598 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Lisbon Oceanarium', 'Large waterfront aquarium in Parque das Nacoes featuring a central marine tank, sharks, and sea otters', '80', '25', 'Esplanada Dom Carlos I, 1990-005 Lisboa, Portugal', 'family')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Parque das Nacoes', 'Modern riverfront district built for Expo 98 featuring contemporary architecture, cable car, and promenades', '75', '0', 'Parque das Nacoes, 1990 Lisboa, Portugal', 'family')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Miradouro de Santa Luzia', 'Scenic terrace in Alfama with bougainvillea, tile panels, and views over terracotta roofs and the river', '45', '0', 'Largo Santa Luzia, 1100-487 Lisboa, Portugal', 'nature')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Miradouro da Senhora do Monte', 'High hilltop viewpoint in Graca offering sweeping panoramas across Lisbon to the castle and bridge', '50', '0', 'Largo Monte Agudo, 1170-252 Lisboa, Portugal', 'nature')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Miradouro de Sao Pedro de Alcantara', 'Two-tiered garden viewpoint near Bairro Alto with sculpted hedges, fountains, and city vistas', '50', '0', 'R. de Sao Pedro de Alcantara, 1200-470 Lisboa, Portugal', 'nature')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Lisbon Cathedral (Se de Lisboa)', 'Romanesque cathedral in Alfama with twin bell towers, rose window, and cloister excavations', '60', '5', 'Largo da Se, 1100-585 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Panteao Nacional', 'Grand Baroque church with a prominent white dome serving as the resting place of notable Portuguese figures', '65', '8', 'Campo de Santa Clara, 1100-471 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Feira da Ladra', 'Long-running open-air flea market in Campo de Santa Clara offering antiques, vintage goods, and curiosities', '70', '0', 'Campo de Santa Clara, 1100-472 Lisboa, Portugal', 'family')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Estrela Basilica and Jardim da Estrela', 'White-domed Neoclassical church paired with a peaceful Victorian park of ponds, trees, and kiosks', '65', '0', 'Praca da Estrela 12, 1200-667 Lisboa, Portugal', 'nature')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('25 de Abril Bridge', 'Long suspension bridge spanning the Tagus River that resembles San Franciscos Golden Gate Bridge', '45', '0', 'Ponte 25 de Abril, Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('LX Factory', 'Creative industrial complex in Alcantara housed in former factories with bookstores, studios, and eateries', '70', '0', 'R. Rodrigues de Faria 103, 1300-501 Lisboa, Portugal', 'family')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Pasteis de Belem', 'Historic bakery near Jeronimos Monastery famed for serving warm custard tarts made from an old recipe', '45', '5', 'R. de Belem 84 92, 1300-085 Lisboa, Portugal', 'family')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Elevador da Gloria', 'Classic yellow funicular tram climbing the steep incline between Restauradores and Bairro Alto', '40', '4', 'Calcada da Gloria, 1250-198 Lisboa, Portugal', 'attraction')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Elevador da Bica', 'Steep street funicular running through a narrow residential lane between Sao Paulo and Bairro Alto', '40', '4', 'R. da Bica de Duarte Belo, 1200-061 Lisboa, Portugal', 'historical')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Monsanto Forest Park', 'Expansive wooded park on the western edge of Lisbon with walking trails, viewpoints, and quiet nature', '75', '0', 'Parque Florestal de Monsanto, Lisboa, Portugal', 'nature')")
cursor_lis.execute("INSERT INTO lisbon VALUES ('Fado Museum (Museu do Fado)', 'Museum in Alfama dedicated to the history, instruments, and voices of Portugals traditional Fado music', '65', '5', 'Largo do Chafariz de Dentro 1, 1100-139 Lisboa, Portugal', 'historical')")

cursor_lis.execute("SELECT * FROM lisbon")
lis_sites = cursor_lis.fetchall()
lisbon_sites = []
conn_lis.close()



BER_siteNames = []
KRA_siteNames = []
AMS_siteNames = []
VEN_siteNames = []
MUN_siteNames = []
PAR_siteNames = []
LON_siteNames = []
ROM_siteNames = []
BAR_siteNames = []
VIE_siteNames = []
IST_siteNames = []
LIS_siteNames = []

for i in ber_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    berlin_sites.append(newsite)
    BER_siteNames.append(sName)

for i in kra_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    krakow_sites.append(newsite)
    KRA_siteNames.append(sName)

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

for i in ven_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    venice_sites.append(newsite)
    VEN_siteNames.append(sName)

for i in mun_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    munich_sites.append(newsite)
    MUN_siteNames.append(sName)

for i in par_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    paris_sites.append(newsite)
    PAR_siteNames.append(sName)

for i in lon_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    london_sites.append(newsite)
    LON_siteNames.append(sName)

for i in rom_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    rome_sites.append(newsite)
    ROM_siteNames.append(sName)

for i in bar_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    barcelona_sites.append(newsite)
    BAR_siteNames.append(sName)

for i in vie_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    vienna_sites.append(newsite)
    VIE_siteNames.append(sName)

for i in lis_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    lisbon_sites.append(newsite)
    LIS_siteNames.append(sName)

for i in ist_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    istanbul_sites.append(newsite)
    IST_siteNames.append(sName)


def gen_BERitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in BER_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = BER_siteNames.index(item)
            newSiteList.append(berlin_sites[locator])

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

def gen_KRAitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in KRA_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = KRA_siteNames.index(item)
            newSiteList.append(krakow_sites[locator])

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

def gen_PARitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in PAR_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = PAR_siteNames.index(item)
            newSiteList.append(paris_sites[locator])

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

def gen_MUNitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in MUN_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = MUN_siteNames.index(item)
            newSiteList.append(munich_sites[locator])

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

def gen_VENitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in VEN_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = VEN_siteNames.index(item)
            newSiteList.append(venice_sites[locator])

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

def gen_LONitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in LON_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = LON_siteNames.index(item)
            newSiteList.append(london_sites[locator])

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

def gen_ROMitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in ROM_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = ROM_siteNames.index(item)
            newSiteList.append(rome_sites[locator])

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

def gen_VIEitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in VIE_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = VIE_siteNames.index(item)
            newSiteList.append(vienna_sites[locator])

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

def gen_ISTitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in IST_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = IST_siteNames.index(item)
            newSiteList.append(istanbul_sites[locator])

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

def gen_BARitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in BAR_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = BAR_siteNames.index(item)
            newSiteList.append(barcelona_sites[locator])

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

def gen_LISitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in LIS_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = LIS_siteNames.index(item)
            newSiteList.append(lisbon_sites[locator])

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





@bp.route('/MAN_itingen', methods=['POST'])
def MAN_itingen():
    if request.method == 'POST':
        siteList = request.form.getlist('sites')
        days = int(request.form['days'])
        city = request.form.get("city")


        if city == "berlin":
            createdItinerary = gen_BERitin(siteList, days)
            cityStrName = " Berlin, Germany"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "krakow":
            createdItinerary = gen_KRAitin(siteList, days)
            cityStrName = " Krakow, Poland"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "amsterdam":
            createdItinerary = gen_AMSitin(siteList, days)
            cityStrName = " Amsterdam, Netherlands"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "venice":
            createdItinerary = gen_VENitin(siteList, days)
            cityStrName = " Venice, Italy"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "munich":
            createdItinerary = gen_MUNitin(siteList, days)
            cityStrName = " Munich, Germany"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "paris":
            createdItinerary = gen_PARitin(siteList, days)
            cityStrName = " Paris, France"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "london":
            createdItinerary = gen_LONitin(siteList, days)
            cityStrName = " London, England"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "rome":
            createdItinerary = gen_ROMitin(siteList, days)
            cityStrName = " Rome, Italy"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "barcelona":
            createdItinerary = gen_BARitin(siteList, days)
            cityStrName = " Barcelona, Spain"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "istanbul":
            createdItinerary = gen_ISTitin(siteList, days)
            cityStrName = " Istanbul, Turkey"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "vienna":
            createdItinerary = gen_VIEitin(siteList, days)
            cityStrName = " Vienna, Austria"
            itin = createdItinerary.printFullItinerary(cityStrName)

        elif city == "lisbon":
            createdItinerary = gen_LISitin(siteList, days)
            cityStrName = " Lisbon, Portugal"
            itin = createdItinerary.printFullItinerary(cityStrName)


        adNum = random.randint(1, 3)
        return render_template('itinerary.html', itin=itin, madeBy="Made by Manual Generation", cityStr=city, adNum=adNum)
    else:
        '''This is never going to happen, so it doesn't really matter where it goes.'''
        return render_template('survey.html')

