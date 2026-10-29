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

bp = Blueprint("krakow", __name__)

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
            
    
        '''This method prints out all the information of the itinerary. It puts it all together. '''
        '''Leave hotel: Start of Day'''
        time = 850
        happening = str(self.time_converter(time))
        happening += "\t"
        happening += "Leave Hotel and go to " + self.__s1.get_name() + ". \n\n"
        time += 50

        '''Arrive at Site 1'''
        happening += str(self.time_converter(time))
        happening += "\tArrive at " + self.__s1.get_name() + ". \n\t\t"
        s1desc = self.__s1.get_desc()
        happening += s1desc + "\n\t\t"
        '''Display Address so user can get the route'''
        happening += "Address: "
        s1address = self.__s1.get_address()
        happening += s1address
        happening += "\n\n"
        '''Account for time spent at the site'''
        time += self.__s1.get_time()

        if self.__s2 != 0:
            '''Leave Site 1, go to Site 2'''
            happening += str(self.time_converter(time))
            happening += "\tLeave " + self.__s1.get_name() + " and go to " + self.__s2.get_name() + ". \n\n"
            time += 50
            
            '''Arrive at Site 2'''
            happening += str(self.time_converter(time))
            happening += "\tArrive at " + self.__s2.get_name() + ". \n\t\t"
            s2desc = self.__s2.get_desc()
            happening += s2desc + "\n\t\t"
            happening += "Address: "
            s2address = self.__s2.get_address()
            happening += s2address
            happening += "\n\n"
            '''Account for time spent at the site'''
            time += self.__s2.get_time()

            if self.__s3 != 0:
                '''Leave Site 2, go to Site 3'''
                happening += str(self.time_converter(time))
                happening += "\tLeave " + self.__s2.get_name() + " and go to " + self.__s3.get_name() + ". \n\n"
                time += 50
            
                '''Arrive at Site 3'''
                happening += str(self.time_converter(time))
                happening += "\tArrive at " + self.__s3.get_name() + ". \n\t\t"
                s3desc = self.__s3.get_desc()
                happening += s3desc + "\n\t\t"
                happening += "Address: "
                s3address = self.__s3.get_address()
                happening += s3address
                happening += "\n\n"
                '''Account for time spent at the site'''
                time += self.__s3.get_time()
            
                if self.__s4 != 0:
                    '''Leave Site 3, go to Site 4'''
                    happening += str(self.time_converter(time))
                    happening += "\tLeave " + self.__s3.get_name() + " and go to " + self.__s4.get_name() + ". \n\n"
                    time += 50
            
                    '''Arrive at Site 4'''
                    happening += str(self.time_converter(time))
                    happening += "\tArrive at " + self.__s4.get_name() + ". \n\t\t"
                    s4desc = self.__s4.get_desc()
                    happening += s4desc + "\n\t\t"
                    happening += "Address: "
                    s4address = self.__s4.get_address()
                    happening += s4address
                    happening += "\n\n"
                    '''Account for time spent at the site'''
                    time += self.__s4.get_time()
            
                    if self.__s5 != 0:
                        '''Leave Site 4, go to Site 5'''
                        happening += str(self.time_converter(time))
                        happening += "\tLeave " + self.__s4.get_name() + " and go to " + self.__s5.get_name() + ". \n\n"
                        time += 50
            
                        '''Arrive at Site 5'''
                        happening += str(self.time_converter(time))
                        happening += "\tArrive at " + self.__s5.get_name() + ". \n\t\t"
                        s5desc = self.__s5.get_desc()
                        happening += s5desc + "\n\t\t"
                        happening += "Address: "
                        s5address = self.__s5.get_address()
                        happening += s5address
                        happening += "\n\n"
                        '''Account for time spent at the site'''
                        time += self.__s5.get_time()
            
                        if self.__s6 != 0:
                            '''Leave Site 5, go to Site 6'''
                            happening += str(self.time_converter(time))
                            happening += "\tLeave " + self.__s6.get_name() + " and go to " + self.__s6.get_name() + ". \n\n"
                            time += 50
            
                            '''Arrive at Site 6'''
                            happening += str(self.time_converter(time))
                            happening += "\tArrive at " + self.__s6.get_name() + ". \n\t\t"
                            s6desc = self.__s6.get_desc()
                            happening += s6desc + "\n\t\t"
                            happening += "Address: "
                            s6address = self.__s6.get_address()
                            happening += s6address
                            happening += "\n\n"
                            '''Account for time spent at the site'''
                            time += self.__s6.get_time()
                        else:
                            '''no site 6, no more time adjustments'''
                    else:
                        '''no site 5, no more time adjustments'''
                else:
                    '''no site 4, no more time adjustments'''
            else:
                '''no site 3, no more time adjustments'''
        else:
            '''no site 2, no more adjustments.'''
            
        return happening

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
                s1GMaddress = s1address + " Krakow, Poland"
                s2GMaddress = self.__s2.get_address() + " Krakow, Poland"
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
                    s2GMaddress = s2address + " Krakow, Poland"
                    s3GMaddress = self.__s3.get_address() + " Krakow, Poland"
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
                        s3GMaddress = s3address + " Krakow, Poland"
                        s4GMaddress = self.__s4.get_address() + " Krakow, Poland"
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
                        time += self.__s5.get_time()
                        happening += "<tr class='itinRows'><td class='itinCol1'><td class='itinCol2'><div class='itinHidden'>h</div></tr>"
                
                        if self.__s5 != 0:
                            '''Leave Site 4, go to Site 5'''
                            time_str = str(self.time_converter(time))
                                                
                            happening += "<tr class='itinRows'>"
                            happening += "<td class='itinCol1'>" + time_str + "</td> <td class='itinCol2'> Leave " + self.__s4.get_name() + " and go to " + self.__s5.get_name() + ".</div> </td> </tr>"
                                                
                            '''Google Maps from Site 4 to Site 5'''
                            s4GMaddress = s4address + " Krakow, Poland"
                            s5GMaddress = self.__s5.get_address() + " Krakow, Poland"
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
                                s5GMaddress = s5address + " Krakow, Poland"
                                s6GMaddress = self.__s6.get_address() + " Krakow, Poland"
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
        "languageCode": "en-US"  # Forces the API to return English instructions
    }
    
    response = requests.post(url, json=payload, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        routes = data.get("routes", [])
        if routes:
            steps_list = []
            for leg in routes[0].get("legs", []):
                for step in leg.get("steps", []):
                    nav_info = step.get("navigationInstruction", {})
                    instruction = nav_info.get("instructions")
                    if instruction:
                        steps_list.append(instruction)
            
            return "<br>".join(steps_list) if steps_list else "Route found, but no step instructions available."
        else:
            return "No transit route found between these locations."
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

KRA_siteNames = []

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

#function to make each site print into a checkbox item that the user can select from the HTML view. 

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



@bp.route('/KRA_itingen', methods=['POST'])
def KRA_itingen():
    if request.method == 'POST':
        '''Grab the selected sites and days from the manual survey'''
        siteList = request.form.getlist('sites')
        days = int(request.form['days'])

        createdItinerary = gen_KRAitin(siteList, days)
        itin = createdItinerary.printFullItinerary()

        return render_template('itinerary.html', itin=itin)
    else:
        return render_template('krakow.html')