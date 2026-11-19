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

bp = Blueprint("london", __name__)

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
                s1GMaddress = s1address + " London, England"
                s2GMaddress = self.__s2.get_address() + " London, England"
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
                    s2GMaddress = s2address + " London, England"
                    s3GMaddress = self.__s3.get_address() + " London, England"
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
                        s3GMaddress = s3address + " London, England"
                        s4GMaddress = self.__s4.get_address() + " London, England"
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
                            s4GMaddress = s4address + " London, England"
                            s5GMaddress = self.__s5.get_address() + " London, England"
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
                                s5GMaddress = s5address + " London, England"
                                s6GMaddress = self.__s6.get_address() + " London, England"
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
cursor_lon.execute("INSERT INTO london VALUES ('British Museum', 'A world-famous museum dedicated to human history, art, and culture', '90', '0', 'Great Russell St, London WC1B 3DG', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('London Eye', 'A giant observation wheel on the South Bank offering panoramic city views', '60', '39', 'Riverside Building, County Hall, London SE1 7PB', 'attraction')")
cursor_lon.execute("INSERT INTO london VALUES ('Buckingham Palace', 'The official London residence and administrative headquarters of the British monarch', '70', '30', 'Westminster, London SW1A 1AA', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Big Ben and Houses of Parliament', 'The iconic clock tower and seat of British parliamentary democracy', '65', '25', 'Westminster, London SW1A 0AA', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('St Pauls Cathedral', 'An iconic cathedral featuring Sir Christopher Wrens magnificent dome', '75', '27', 'St. Pauls Churchyard, London EC4M 8AD', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Westminster Abbey', 'A Gothic abbey church used for coronations and royal weddings', '75', '32', '20 Deans Yd, London SW1P 3PA', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Tower Bridge', 'A historic Victorian combined bascule and suspension bridge across the Thames', '60', '13', 'Tower Bridge Rd, London SE1 2UP', 'landmark')")
cursor_lon.execute("INSERT INTO london VALUES ('National Gallery', 'An art museum housing a collection of over 2,300 paintings in Trafalgar Square', '80', '0', 'Trafalgar Square, London WC2N 5DN', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('Tate Modern', 'A renowned contemporary art gallery housed in a former power station', '80', '0', 'Bankside, London SE1 9TG', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('Natural History Museum', 'A museum showcasing vast exhibits of natural history and dinosaur skeletons', '85', '0', 'Cromwell Rd, London SW7 5BD', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('Science Museum', 'An interactive museum celebrating world-changing scientific achievements', '80', '0', 'Exhibition Rd, London SW7 2DD', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('Victoria and Albert Museum', 'The worlds leading museum of art, design, and performance', '85', '0', 'Cromwell Rd, London SW7 2RL', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('Hyde Park', 'One of the largest and most famous royal parks in central London', '70', '0', 'London, UK', 'park')")
cursor_lon.execute("INSERT INTO london VALUES ('Regents Park', 'A scenic royal park featuring beautiful rose gardens and London Zoo', '70', '0', 'London, UK', 'park')")
cursor_lon.execute("INSERT INTO london VALUES ('Covent Garden', 'A vibrant district known for shopping, street performers, and the market', '70', '0', 'London WC2E 8RF', 'entertainment')")
cursor_lon.execute("INSERT INTO london VALUES ('Borough Market', 'A historic and diverse market famous for gourmet food and street eats', '65', '0', '8 Southwark St, London SE1 1TL', 'food')")
cursor_lon.execute("INSERT INTO london VALUES ('The View from The Shard', 'An observation deck atop Western Europes tallest building', '60', '32', '32 London Bridge St, London SE1 9SG', 'attraction')")
cursor_lon.execute("INSERT INTO london VALUES ('Kensington Palace', 'A royal residence set within Kensington Gardens', '70', '20', 'Kensington Gardens, London W8 4PX', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Hampton Court Palace', 'The historic Tudor palace of King Henry VIII with famous maze gardens', '90', '32', 'East Molesey KT8 9AU', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Greenwich Park', 'Historic park offering sweeping views across the Thames and the Royal Observatory', '75', '0', 'London SE10 8QY', 'park')")
cursor_lon.execute("INSERT INTO london VALUES ('Royal Observatory Greenwich', 'Home of Greenwich Mean Time and the Prime Meridian line', '70', '22', 'Blackheath Ave, London SE10 8XJ', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('Tate Britain', 'An art gallery housing the national collection of British art from 1500 to the present', '75', '0', 'Millbank, London SW1P 4RG', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('Shakespeare Globe', 'A faithful reconstruction of Shakespeares open-air Elizabethan theatre', '70', '25', '21 New Globe Walk, London SE1 9DT', 'entertainment')")
cursor_lon.execute("INSERT INTO london VALUES ('Sky Garden', 'A lush public garden spread across three stories with 360-degree views', '60', '0', '1 Sky Garden Walk, London EC3M 8AF', 'attraction')")
cursor_lon.execute("INSERT INTO london VALUES ('Madame Tussauds London', 'The world-famous wax museum featuring hyper-realistic celebrity figures', '75', '39', 'Marylebone Rd, London NW1 5LR', 'attraction')")
cursor_lon.execute("INSERT INTO london VALUES ('Churchill War Rooms', 'The subterranean underground bunker used by Winston Churchill during WWII', '75', '30', 'Clarence St, London SW1A 2AQ', 'historical')")
cursor_lon.execute("INSERT INTO london VALUES ('Imperial War Museum', 'A powerful museum illustrating conflicts from World War I to the present day', '80', '0', 'Lambeth Rd, London SE1 6HZ', 'museum')")
cursor_lon.execute("INSERT INTO london VALUES ('Piccadilly Circus', 'A bustling hub known for its dazzling neon billboards and iconic fountain', '60', '0', 'London W1J 7SE', 'landmark')")
cursor_lon.execute("INSERT INTO london VALUES ('Trafalgar Square', 'A public square dominated by Nelsons Column and guardian lions', '60', '0', 'Trafalgar Sq, London WC2N 5DS', 'landmark')")
cursor_lon.execute("INSERT INTO london VALUES ('St James Park', 'The oldest royal park, featuring a lake filled with pelicans and views of Buckingham Palace', '65', '0', 'London SW1A 2BJ', 'park')")
cursor_lon.execute("INSERT INTO london VALUES ('Portobello Road Market', 'A famous street market known for antiques, fashion, and colorful houses', '70', '0', 'Portobello Rd, London W11 1LA', 'shopping')")

cursor_lon.execute("SELECT * FROM london")
lon_sites = cursor_lon.fetchall()
london_sites = []
conn_lon.close()

LON_siteNames = []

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


@bp.route('/LON_itingen', methods=['POST'])
def LON_itingen():
    if request.method == 'POST':
        '''Grab the selected sites and days from the manual survey'''
        siteList = request.form.getlist('sites')
        days = int(request.form['days'])

        createdItinerary = gen_LONitin(siteList, days)
        itin = createdItinerary.printFullItinerary()

        return render_template('itinerary.html', itin=itin)
    else:
        return render_template('london.html')