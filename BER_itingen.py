from flask import Flask, request, render_template, redirect, url_for, session, Blueprint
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



bp = Blueprint("berlin", __name__)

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

    def removeSite(self, siteNum):

        if siteNum == 1:
            '''Remove Site 1, move the other days forward like Site 2 into 1, Site 3 into 2, Site 4 into 3'''
            self.__s1 = 0

            if self.__s2 != 0:
                self.__s1 = self.__s2
                self.__s2 = 0

                if self.__s3 != 0:
                    self.__s2 = self.__s3
                    self.__s3 = 0

                    if self.__s4 != 0:
                        self.__s3 = self.__s4
                        self.__s4 = 0

                        if self.__s5 != 0:
                            self.__s4 = self.__s5
                            self.__s5 = 0

                            if self.__s6 != 0:
                                self.__s5 = self.__s6
                                self.__s6 = 0

        elif siteNum == 2:
            self.__s2 = 0

            if self.__s3 != 0:
                self.__s2 = self.__s3
                self.__s3 = 0
            
                if self.__s4 != 0:
                    self.__s3 = self.__s4
                    self.__s4 = 0
            
                    if self.__s5 != 0:
                        self.__s4 = self.__s5
                        self.__s5 = 0
            
                        if self.__s6 != 0:
                            self.__s5 = self.__s6
                            self.__s6 = 0

        elif siteNum == 3:
            self.__s3 = 0
      
            if self.__s4 != 0:
                self.__s3 = self.__s4
                self.__s4 = 0
                    
                if self.__s5 != 0:
                    self.__s4 = self.__s5
                    self.__s5 = 0
                    
                    if self.__s6 != 0:
                        self.__s5 = self.__s6
                        self.__s6 = 0

        elif siteNum == 4:
            self.__s4 = 0

            if self.__s5 != 0:
                self.__s4 = self.__s5
                self.__s5 = 0
                        
                if self.__s6 != 0:
                    self.__s5 = self.__s6
                    self.__s6 = 0

        elif siteNum == 5:
            self.__s5 = 0

            if self.__s6 != 0:
                self.__s5 = self.__s6
                self.__s6 = 0

        elif siteNum == 6:
            self.__s6 = 0

        else:
            '''This will never happen.'''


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
                happening += "<td class='itinCol2'> Arrive at Site 1: " + self.__s1.get_name() + "</td> </tr>"
    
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
                    s1GMaddress = s1address + " Berlin, Germany"
                    s2GMaddress = self.__s2.get_address() + " Berlin, Germany"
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
                    happening += "<td class='itinCol2'> Arrive at Site 2: " + self.__s2.get_name() + "</td> </tr>"
                    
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
                        s2GMaddress = s2address + " Berlin, Germany"
                        s3GMaddress = self.__s3.get_address() + " Berlin, Germany"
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
                        happening += "<td class='itinCol2'> Arrive at Site 3: " + self.__s3.get_name() + "</td> </tr>"
                                        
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
                            s3GMaddress = s3address + " Berlin, Germany"
                            s4GMaddress = self.__s4.get_address() + " Berlin, Germany"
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
                            happening += "<td class='itinCol2'> Arrive at Site 4: " + self.__s4.get_name() + "</td> </tr>"
                                                                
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
                                s4GMaddress = s4address + " Berlin, Germany"
                                s5GMaddress = self.__s5.get_address() + " Berlin, Germany"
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
                                happening += "<td class='itinCol2'> Arrive at Site 5: " + self.__s5.get_name() + "</td> </tr>"
                                                                    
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
                                    s5GMaddress = s5address + " Berlin, Germany"
                                    s6GMaddress = self.__s6.get_address() + " Berlin, Germany"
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
                                    happening += "<td class='itinCol2'> Arrive at Site 6: " + self.__s6.get_name() + "</td> </tr>"
                                                                        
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

    def removeDay(self, dayNum):

        if dayNum == 1:
            '''Remove Day 1, move the other days forward like Day 2 into 1, Day 3 into 2, Day 4 into 3'''
            self.__d1 = 0

            if self.__d2 != 0:
                self.__d1 = self.__d2
                self.__d2 = 0

                if self.__d3 != 0:
                    self.__d2 = self.__d3
                    self.__d3 = 0

                    if self.__d4 != 0:
                        self.__d3 = self.__d4
                        self.__d4 = 0

        elif dayNum == 2:
            self.__d2 = 0

            if self.__d3 != 0:
                self.__d2 = self.__d3
                self.__d3 = 0

                if self.__d4 != 0:
                    self.__d3 = self.__d4
                    self.__d4 = 0

        elif dayNum == 3:
            self.__d3 = 0

            if self.__d4 != 0:
                self.__d3 = self.__d4
                self.__d4 = 0

        elif dayNum == 4:
            self.__d4 = 0

        else:
            '''This will never happen.'''



def get_travel_time_minutes(origin: str, destination: str) -> int:
    url = "https://routes.googleapis.com/directions/v2:computeRoutes"
    
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY, 
        "X-Goog-FieldMask": "routes.duration"
    }
    
    payload = {
        "origin": {"address": origin},
        "destination": {"address": destination},
        "travelMode": "TRANSIT"  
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
        return "No route found between these locations. Please manually determine the route. Sorry!"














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
cursor.execute("INSERT INTO berlin VALUES ('Britzer Garden', 'A expansive landscaped park in southern Berlin featuring themed gardens, lakes, and playgrounds.', '250', '5', 'Sangerhauser Weg 1', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('AquaDom & SEA LIFE Berlin', 'An immersive underwater experience featuring a massive cylindrical aquarium and diverse marine life.', '200', '18', 'Spandauer Straße 3', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Gleisdreieck Park', 'A contemporary urban park built on former railway yards, featuring green spaces and sports areas.', '150', '0', 'Möckernstraße 26', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Potsdamer Platz', 'A bustling square and business hub known for its striking modern architecture and entertainment venues.', '250', '0', 'Potsdamer Platz', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Palace of Tears', 'A former border crossing terminal at Friedrichstraße station documenting the division of Germany.', '100', '0', 'Reichstagufer 17', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Treptower Park', 'A sprawling park along the Spree River housing the monumental Soviet War Memorial.', '200', '0', 'Puschkinallee', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('German Technology Museum', 'A vast museum celebrating industrial history with historic trains, ships, and aircraft exhibits.', '300', '12', 'Trebbiner Straße 9', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Nikolaiviertel', 'Berlins oldest residential quarter, carefully restored with historic alleyways and cozy restaurants.', '75', '0', 'Nikolaikirchplatz', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Britzer Garden', 'A expansive landscaped park in southern Berlin featuring themed gardens, lakes, and playgrounds.', '250', '5', 'Sangerhauser Weg 1', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Charlottenburg Palace Park', 'Expansive baroque gardens surrounding the historic Prussian royal residence.', '150', '0', 'Spandauer Damm 10-22', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Tempelhofer Feld', 'A vast former airport field now serving as a popular public park for recreation.', '300', '0', 'Tempelhofer Damm', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Gendarmenmarkt', 'One of Berlins most beautiful squares, framed by the Konzerthaus and two symmetrical cathedrals.', '75', '0', 'Gendarmenmarkt', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Kaiser Wilhelm Memorial Church', 'A striking landmark featuring a ruined tower preserved as a memorial beside a modern church.', '50', '0', 'Breitscheidplatz', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Mauerpark', 'A vibrant public park famous for its lively Sunday open-air karaoke and flea market.', '200', '0', 'Bernauer Straße 63-64', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Botanical Garden Berlin', 'One of the largest and most diverse botanical gardens in the world with historic greenhouses.', '250', '10', 'Königin-Luise-Straße 6-8', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('East Side Mall', 'A modern shopping center located right next to the East Side Gallery.', '150', '0', 'Tamara-Danz-Straße 11', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Jüdisches Museum Berlin', 'A striking architectural masterpiece exploring two millennia of German-Jewish history.', '200', '10', 'Lindenstraße 9-14', 'historical')")



cursor.execute("SELECT * FROM berlin")
ber_sites = cursor.fetchall()
berlin_sites = []
conn.close()

BER_siteNames = []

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

#function to make each site print into a checkbox item that the user can select from the HTML view. 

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




@bp.route('/BER_itingen', methods=['POST'])
def BER_itingen():
    if request.method == 'POST':
        '''Grab the selected sites and days from the manual survey'''
        siteList = request.form.getlist('sites')
        days = int(request.form['days'])

        createdItinerary = gen_BERitin(siteList, days)
        itin = createdItinerary.printFullItinerary()

        return render_template('itinerary.html', itin=itin)
    else:
        return render_template('berlin.html')