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

bp = Blueprint("venice", __name__)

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
                s1GMaddress = s1address + " Venice, Italy"
                s2GMaddress = self.__s2.get_address() + " Venice, Italy"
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
                    s2GMaddress = s2address + " Venice, Italy"
                    s3GMaddress = self.__s3.get_address() + " Venice, Italy"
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
                        s3GMaddress = s3address + " Venice, Italy"
                        s4GMaddress = self.__s4.get_address() + " Venice, Italy"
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
                            s4GMaddress = s4address + " Venice, Italy"
                            s5GMaddress = self.__s5.get_address() + " Venice, Italy"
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
                                s5GMaddress = s5address + " Venice, Italy"
                                s6GMaddress = self.__s6.get_address() + " Venice, Italy"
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

VEN_siteNames = []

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

#function to make each site print into a checkbox item that the user can select from the HTML view. 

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



@bp.route('/VEN_itingen', methods=['POST'])
def VEN_itingen():
    if request.method == 'POST':
        '''Grab the selected sites and days from the manual survey'''
        siteList = request.form.getlist('sites')
        days = int(request.form['days'])

        createdItinerary = gen_VENitin(siteList, days)
        itin = createdItinerary.printFullItinerary()

        return render_template('itinerary.html', itin=itin)
    else:
        return render_template('venice.html')